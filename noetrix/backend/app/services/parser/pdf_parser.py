"""Extract structured text and formatting metrics from PDF files using pdfplumber."""

import io
import re
import pdfplumber

from app.schemas.resume import ParsedResume, WorkEntry, ProjectEntry
from app.services.parser.contact_extractor import extract_contact_info
from app.services.parser.section_detector import split_into_sections
from app.services.parser.text_parser import (
    extract_resume_skills,
    parse_certifications,
    parse_education_entries,
    parse_experience_or_projects,
)


def detect_page_columns(words: list[dict], page_width: float) -> int:
    """Detect whether a page has a multi-column or sidebar layout by analyzing word x-positions."""
    if len(words) < 20 or page_width <= 0:
        return 1

    total = len(words)
    # Check candidate vertical gutters across page width (from ~28% to 72%)
    # Covers standard 50/50 two-column layouts as well as 30/70 and 70/30 sidebar layouts.
    for split_ratio in [0.28, 0.33, 0.40, 0.50, 0.60, 0.67, 0.72]:
        g_left = page_width * (split_ratio - 0.03)
        g_right = page_width * (split_ratio + 0.03)

        words_in_gutter = sum(1 for w in words if w["x0"] < g_right and w["x1"] > g_left)
        crossing_ratio = words_in_gutter / total

        left_count = sum(1 for w in words if w["x1"] <= g_left)
        right_count = sum(1 for w in words if w["x0"] >= g_right)

        # In true 2-column or sidebar layouts:
        # 1. Very few words cross the vertical gutter (< 5% of all words)
        # 2. Both sides contain a substantial share of content (>= 15% on each side)
        if crossing_ratio < 0.05 and (left_count / total) >= 0.15 and (right_count / total) >= 0.15:
            return 2

    return 1


def compute_parse_confidence(
    sections_detected: list[str],
    work_entries: list[WorkEntry],
    project_entries: list[ProjectEntry],
    contact
) -> float:
    """Compute parse confidence based on sections detected, bullet recovery, and contact completeness."""
    # 1. Section score (weight 0.40)
    sec_count = len(sections_detected)
    if sec_count >= 4:
        sec_score = 1.0
    elif sec_count == 3:
        sec_score = 0.90
    elif sec_count == 2:
        sec_score = 0.65
    elif sec_count == 1:
        sec_score = 0.40
    else:
        sec_score = 0.15

    # 2. Bullets score (weight 0.35)
    total_bullets = sum(len(w.bullets) for w in work_entries) + sum(len(p.bullets) for p in project_entries)
    if total_bullets >= 4:
        bullet_score = 1.0
    elif total_bullets >= 2:
        bullet_score = 0.80
    elif total_bullets >= 1:
        bullet_score = 0.60
    else:
        bullet_score = 0.20

    # 3. Contact completeness score (weight 0.25)
    contact_fields = sum(1 for f in [contact.name, contact.email, contact.phone] if f and str(f).strip())
    contact_score = contact_fields / 3.0

    confidence = round(0.40 * sec_score + 0.35 * bullet_score + 0.25 * contact_score, 2)
    return max(0.1, min(1.0, confidence))


def parse_pdf_bytes(file_bytes: bytes, filename: str = "resume.pdf") -> ParsedResume:
    """Parse resume PDF into structured ParsedResume object with robust bullet joining and section extraction."""
    full_text_pages: list[str] = []
    has_tables = False
    per_page_columns: list[int] = []

    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text(layout=True) or ""
                full_text_pages.append(page_text)

                tables = page.extract_tables()
                if tables and len(tables) > 0:
                    has_tables = True

                words = page.extract_words()
                cols = detect_page_columns(words, page.width)
                per_page_columns.append(cols)

    except Exception:
        full_text_pages.append(file_bytes.decode("utf-8", errors="ignore"))

    detected_columns = 2 if any(c == 2 for c in per_page_columns) else 1

    raw_text = "\n".join(full_text_pages).strip()
    contact = extract_contact_info(raw_text)
    sections = split_into_sections(raw_text)

    work_entries: list[WorkEntry] = parse_experience_or_projects(sections.get("experience", []), is_project=False)
    project_entries: list[ProjectEntry] = parse_experience_or_projects(sections.get("projects", []), is_project=True)
    edu_entries = parse_education_entries(sections.get("education", []))
    certifications = parse_certifications(sections)
    skills = extract_resume_skills(sections, raw_text)

    sections_detected = [k for k, v in sections.items() if len(v) > 0 and k != "header" and k != "other"]
    confidence = compute_parse_confidence(sections_detected, work_entries, project_entries, contact)

    return ParsedResume(
        filename=filename,
        raw_text=raw_text,
        contact=contact,
        summary="\n".join(sections.get("summary", [])),
        sections_detected=sections_detected,
        work_experience=work_entries,
        education=edu_entries,
        skills=skills,
        projects=project_entries,
        certifications=certifications,
        parse_confidence=confidence,
        detected_columns=detected_columns,
        has_tables=has_tables
    )
