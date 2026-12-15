"""Extract structured text and formatting metrics from raw text resumes."""

import re
from app.schemas.resume import ParsedResume, WorkEntry, EduEntry, ProjectEntry
from app.services.parser.contact_extractor import extract_contact_info
from app.services.parser.section_detector import split_into_sections
from app.nlp.tokenizer import word_boundary_match
from app.nlp.tfidf import ALL_TAXONOMY_SKILLS

DATE_PATTERN = re.compile(
    r"\b(20\d\d|19\d\d|present|current|jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\b",
    re.IGNORECASE,
)
DATE_SPAN_RE = re.compile(
    r"\(?\b(?:(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s*)?(?:19|20)\d{2}"
    r"(?:\s*[-–—to]+\s*(?:(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s*)?(?:(?:19|20)\d{2}|present|current))?\)?",
    re.IGNORECASE,
)
BULLET_PREFIX = re.compile(r"^[\-\•\*\–\—\>]\s*|^\d+[\.\)]\s*|^\(cid:\d+\)\s*")


def _split_header_parts(trimmed: str) -> tuple[list[str], str]:
    """Split a role/project header on delimiters and multi-space alignment, separating date spans from company/name."""
    raw_parts = []
    for seg in re.split(r"\s*[\|\—\–]\s*", trimmed):
        for sub in re.split(r"\s{2,}", seg.strip()):
            clean_sub = sub.strip()
            if clean_sub:
                raw_parts.append(clean_sub)

    dates_str = ""
    non_date_parts: list[str] = []
    for part in raw_parts:
        dm = DATE_SPAN_RE.search(part)
        if dm and any(ch.isdigit() for ch in dm.group(0)):
            if not dates_str:
                dates_str = dm.group(0).strip("()")
            remainder = " ".join((part[: dm.start()] + " " + part[dm.end() :]).split()).strip(" |–—,-")
            if remainder:
                non_date_parts.append(remainder)
        elif not dates_str and DATE_PATTERN.search(part):
            dates_str = part
        else:
            non_date_parts.append(" ".join(part.split()))

    return non_date_parts, dates_str


def parse_experience_or_projects(lines: list[str], is_project: bool = False):
    """Parse section lines into WorkEntry or ProjectEntry objects with bullet support."""
    entries = []
    current = None

    for line in lines:
        trimmed = line.strip()
        if not trimmed:
            continue

        is_bullet = bool(BULLET_PREFIX.match(trimmed))
        clean_content = BULLET_PREFIX.sub("", trimmed).strip()

        has_date = bool(DATE_PATTERN.search(trimmed))
        has_separator = any(sep in trimmed for sep in [" | ", " — ", " – ", " - "]) and len(trimmed) < 100
        is_tech_stack_line = bool(
            re.match(
                r"^(tech\s+stack|technologies|tools|flask|react|python|node)[\s\:\·]",
                clean_content,
                re.I,
            )
        )

        if is_tech_stack_line and is_project and current:
            tech_content = re.sub(
                r"^(?:tech\s+stack|technologies|tools)[\s\:\·]+",
                "",
                clean_content,
                flags=re.I,
            ).strip()
            for t in re.split(r"[,\|/•·]", tech_content):
                t_clean = t.strip()
                if t_clean and t_clean not in current.technologies:
                    current.technologies.append(t_clean)
            continue

        if (has_date or has_separator) and not is_bullet:
            if current and (current.bullets or getattr(current, "title", None) or getattr(current, "name", None)):
                entries.append(current)

            non_date_parts, dates_str = _split_header_parts(trimmed)

            if is_project:
                proj_name = non_date_parts[0] if non_date_parts else trimmed
                tech_raw = non_date_parts[1] if len(non_date_parts) > 1 else ""
                techs = [t.strip() for t in re.split(r"[,\|/•·]", tech_raw) if t.strip()] if tech_raw else []
                current = ProjectEntry(
                    id=f"proj_{len(entries)+1}",
                    name=proj_name,
                    dates=dates_str,
                    technologies=techs,
                    bullets=[],
                )
            else:
                title = non_date_parts[0] if non_date_parts else "Role"
                company = non_date_parts[1] if len(non_date_parts) > 1 else ""
                current = WorkEntry(
                    id=f"exp_{len(entries)+1}",
                    title=title,
                    company=company,
                    dates=dates_str,
                    bullets=[],
                )
        elif is_bullet:
            if current is None:
                if is_project:
                    current = ProjectEntry(id=f"proj_{len(entries)+1}", name="Projects", bullets=[], technologies=[])
                else:
                    current = WorkEntry(id=f"exp_{len(entries)+1}", title="Experience", bullets=[])
            if not is_tech_stack_line:
                current.bullets.append(clean_content)
        else:
            if current and current.bullets and not is_tech_stack_line:
                current.bullets[-1] = f"{current.bullets[-1]} {trimmed}"
            elif current is None:
                if is_project:
                    current = ProjectEntry(id=f"proj_{len(entries)+1}", name=trimmed, bullets=[], technologies=[])
                else:
                    current = WorkEntry(id=f"exp_{len(entries)+1}", title=trimmed, bullets=[])

    if current and (current.bullets or getattr(current, "title", None) or getattr(current, "name", None)):
        entries.append(current)

    return entries


def parse_education_entries(edu_lines: list[str]) -> list[EduEntry]:
    """Parse education section lines into structured EduEntry list."""
    edu_entries: list[EduEntry] = []
    if not edu_lines:
        return edu_entries

    raw_inst = edu_lines[0]
    inst = " ".join(raw_inst.split())
    deg = ""
    deg_pattern = re.compile(
        r"\b(?:bachelor|b\.tech|btech|b\.sc|b\.s|bs|b\.e|bca|master|m\.tech|mtech|m\.sc|m\.s|ms|mca|mba|phd|doctorate|degree|diploma)\b",
        re.IGNORECASE,
    )
    for el in edu_lines:
        if deg_pattern.search(el):
            deg = " ".join(el.split())
            break

    extracted_dates = ""
    if deg:
        date_match = DATE_SPAN_RE.search(deg)
        if date_match and any(char.isdigit() for char in date_match.group(0)):
            extracted_dates = date_match.group(0).strip("()")
            deg_cleaned = deg[: date_match.start()] + deg[date_match.end() :]
            deg = re.sub(r"[\s\|\—\–\,\-]+$", "", deg_cleaned).strip()
            deg = re.sub(r"^[\s\|\—\–\,\-]+", "", deg).strip()

    if not extracted_dates:
        for el in edu_lines:
            dm = DATE_SPAN_RE.search(el)
            if dm and any(char.isdigit() for char in dm.group(0)):
                extracted_dates = dm.group(0).strip("()")
                break

    # Strip right-aligned or trailing date span from institution name (e.g. "UC Berkeley   2015 - 2019")
    inst_dm = DATE_SPAN_RE.search(inst)
    if inst_dm and any(char.isdigit() for char in inst_dm.group(0)):
        if not extracted_dates:
            extracted_dates = inst_dm.group(0).strip("()")
        inst_cleaned = " ".join((inst[: inst_dm.start()] + " " + inst[inst_dm.end() :]).split())
        inst = re.sub(r"[\s\|\—\–\,\-]+$", "", inst_cleaned).strip()
        inst = re.sub(r"^[\s\|\—\–\,\-]+", "", inst).strip() or inst

    edu_entries.append(
        EduEntry(
            id="edu_1",
            institution=inst,
            degree=deg or (" ".join(edu_lines[1].split()) if len(edu_lines) > 1 else ""),
            dates=extracted_dates,
            bullets=[
                " ".join(el.split())
                for el in edu_lines
                if el != raw_inst and " ".join(el.split()) != inst and " ".join(el.split()) != deg and el.strip() != extracted_dates
            ],
        )
    )
    return edu_entries


def parse_certifications(sections: dict[str, list[str]]) -> list[str]:
    """Extract certification names from certifications or education sections."""
    raw_cert_lines = list(sections.get("certifications", []))
    if not raw_cert_lines:
        for el in sections.get("education", []):
            if any(
                kw in el.lower()
                for kw in [
                    "certif",
                    "skillsbuild",
                    "camp",
                    "coursera",
                    "udemy",
                    "credential",
                    "license",
                    "forage",
                    "job simulation",
                ]
            ):
                raw_cert_lines.append(el)

    certifications = []
    for c_line in raw_cert_lines:
        clean_c = BULLET_PREFIX.sub("", c_line).strip()
        if not clean_c or len(clean_c) <= 3:
            continue
        pipe_parts = clean_c.split("|")
        for part in pipe_parts:
            part = part.strip()
            if not part:
                continue
            if ":" in part and any(
                ckw in part.lower()
                for ckw in [
                    "skillsbuild",
                    "forage",
                    "certif",
                    "camp",
                    "ibm",
                    "simulation",
                ]
            ):
                prefix, rest = part.split(":", 1)
                sub_certs = [c.strip() for c in rest.split(",") if len(c.strip()) > 2]
                if sub_certs:
                    for sc in sub_certs:
                        certifications.append(f"{prefix.strip()}: {sc}")
                else:
                    certifications.append(part)
            else:
                certifications.append(part)
    return certifications


def compute_text_confidence(
    sections_detected: list[str],
    work_entries: list[WorkEntry],
    project_entries: list[ProjectEntry],
    contact,
) -> float:
    """Compute parse confidence for text input."""
    sec_count = len(sections_detected)
    sec_score = 1.0 if sec_count >= 4 else (0.90 if sec_count == 3 else (0.65 if sec_count == 2 else 0.40))
    total_bullets = sum(len(w.bullets) for w in work_entries) + sum(len(p.bullets) for p in project_entries)
    bullet_score = 1.0 if total_bullets >= 4 else (0.80 if total_bullets >= 2 else (0.60 if total_bullets >= 1 else 0.20))
    contact_fields = sum(1 for f in [contact.name, contact.email, contact.phone] if f and str(f).strip())
    contact_score = contact_fields / 3.0
    confidence = round(0.40 * sec_score + 0.35 * bullet_score + 0.25 * contact_score, 2)
    return max(0.1, min(1.0, confidence))


def extract_resume_skills(sections: dict[str, list[str]], raw_text: str) -> list[str]:
    """Extract canonical taxonomy skills from structured sections (skills, experience, projects, summary) and sparse raw fallback."""
    structured_chunks = (
        list(sections.get("skills", []))
        + list(sections.get("experience", []))
        + list(sections.get("projects", []))
        + list(sections.get("summary", []))
    )
    structured_text = " ".join(structured_chunks).lower()
    extracted_skills: set[str] = set()
    for skill in ALL_TAXONOMY_SKILLS:
        if word_boundary_match(skill, structured_text) or (
            skill == "rest api" and word_boundary_match("rest apis", structured_text)
        ):
            extracted_skills.add(skill)

    if len(extracted_skills) < 8:
        lower_raw = raw_text.lower()
        for skill in ALL_TAXONOMY_SKILLS:
            if word_boundary_match(skill, lower_raw) or (
                skill == "rest api" and word_boundary_match("rest apis", lower_raw)
            ):
                extracted_skills.add(skill)

    return sorted(extracted_skills)


def parse_resume_text(raw_text: str, filename: str = "resume.txt") -> ParsedResume:
    """Parse plain text or markdown resume into structured ParsedResume object."""
    clean_text = raw_text.strip()
    contact = extract_contact_info(clean_text)
    sections = split_into_sections(clean_text)

    work_entries: list[WorkEntry] = parse_experience_or_projects(sections.get("experience", []), is_project=False)
    project_entries: list[ProjectEntry] = parse_experience_or_projects(sections.get("projects", []), is_project=True)
    edu_entries: list[EduEntry] = parse_education_entries(sections.get("education", []))
    certifications: list[str] = parse_certifications(sections)
    skills = extract_resume_skills(sections, clean_text)

    sections_detected = [k for k, v in sections.items() if len(v) > 0 and k not in ("header", "other")]
    confidence = compute_text_confidence(sections_detected, work_entries, project_entries, contact)

    return ParsedResume(
        filename=filename,
        raw_text=clean_text,
        contact=contact,
        summary="\n".join(sections.get("summary", [])),
        sections_detected=sections_detected,
        work_experience=work_entries,
        education=edu_entries,
        skills=skills,
        projects=project_entries,
        certifications=certifications,
        parse_confidence=confidence,
        detected_columns=1,
        has_tables=False,
    )
