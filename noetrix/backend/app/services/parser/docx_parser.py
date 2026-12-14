"""Extract structured text and formatting metrics from DOCX files using python-docx."""

import io
import docx

from app.schemas.resume import ParsedResume
from app.services.parser.contact_extractor import extract_contact_info
from app.services.parser.section_detector import split_into_sections
from app.services.parser.text_parser import (
    parse_experience_or_projects,
    parse_education_entries,
    parse_certifications,
    compute_text_confidence,
)
from app.nlp.tokenizer import word_boundary_match
from app.nlp.tfidf import ALL_TAXONOMY_SKILLS


def parse_docx_bytes(file_bytes: bytes, filename: str = "resume.docx") -> ParsedResume:
    """Parse resume DOCX into structured ParsedResume object."""
    doc = docx.Document(io.BytesIO(file_bytes))
    paragraphs_text = []

    for para in doc.paragraphs:
        t = para.text.strip()
        if t:
            paragraphs_text.append(t)

    # Check tables
    has_tables = len(doc.tables) > 0
    for table in doc.tables:
        for row in table.rows:
            row_text = " | ".join(cell.text.strip() for cell in row.cells if cell.text.strip())
            if row_text:
                paragraphs_text.append(row_text)

    raw_text = "\n".join(paragraphs_text).strip()
    contact = extract_contact_info(raw_text)
    sections = split_into_sections(raw_text)

    work_entries = parse_experience_or_projects(sections.get("experience", []), is_project=False)
    project_entries = parse_experience_or_projects(sections.get("projects", []), is_project=True)
    edu_entries = parse_education_entries(sections.get("education", []))
    certifications = parse_certifications(sections)

    # Skills
    skills_lines = sections.get("skills", [])
    extracted_skills: set[str] = set()
    skills_text = " ".join(skills_lines).lower()
    for skill in ALL_TAXONOMY_SKILLS:
        if word_boundary_match(skill, skills_text):
            extracted_skills.add(skill)

    if len(extracted_skills) < 8:
        lower_raw = raw_text.lower()
        for skill in ALL_TAXONOMY_SKILLS:
            if word_boundary_match(skill, lower_raw):
                extracted_skills.add(skill)

    sections_detected = [k for k, v in sections.items() if len(v) > 0 and k != "header" and k != "other"]
    confidence = compute_text_confidence(sections_detected, work_entries, project_entries, contact)

    return ParsedResume(
        filename=filename,
        raw_text=raw_text,
        contact=contact,
        summary="\n".join(sections.get("summary", [])),
        sections_detected=sections_detected,
        work_experience=work_entries,
        education=edu_entries,
        skills=sorted(list(extracted_skills)),
        projects=project_entries,
        certifications=certifications,
        parse_confidence=confidence,
        detected_columns=1,
        has_tables=has_tables
    )
