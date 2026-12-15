"""Regression tests covering NLP, scoring, parser, and MCP fixes."""

from datetime import date
import io
from docx import Document
from fastapi.testclient import TestClient

from app.main import app
from app.nlp.synonyms import normalize_term
from app.nlp.tfidf import extract_jd_keywords
from app.schemas.jd import JDFeatures
from app.schemas.resume import ParsedResume, WorkEntry, ProjectEntry, EduEntry, ContactInfo
from app.services.parser.docx_parser import parse_docx_bytes
from app.services.scorer.education_scorer import score_education
from app.services.scorer.experience_scorer import estimate_years_of_experience
from app.services.scorer.keyword_scorer import score_keywords


def test_synonyms_normalize_symmetrically_and_avoid_cv_false_positive():
    assert normalize_term("aws") == "aws"
    assert normalize_term("amazon web services") == "aws"
    assert normalize_term("nlp") == "nlp"
    assert normalize_term("natural language processing") == "nlp"
    assert normalize_term("cv") == "cv"


def test_extract_jd_keywords_excludes_cross_bullet_junk_bigrams():
    jd = """Senior Backend Engineer (Python / FastAPI)
Requirements:
- 5+ years of software engineering experience in backend systems
- Strong proficiency in Python, FastAPI, Docker, and PostgreSQL
- Proven track record building high-throughput microservices and REST APIs
- Familiarity with AWS, Kubernetes, and Redis caching
Responsibilities:
- Architect and scale distributed backend microservices
- Optimize database queries and improve API response latency
- Collaborate with frontend engineers to ship critical product features"""
    kws = extract_jd_keywords(jd, top_n=25)
    for bad in [
        "proven building",
        "queries improve",
        "scale distributed",
        "ship critical",
        "postgresql proven",
        "latency collaborate",
        "python fastapi",
        "architect",
        "engineers",
        "api",
    ]:
        assert bad not in kws, f"Junk keyword leaked: {bad}"
    for good in ["python", "fastapi", "docker", "postgresql", "aws", "kubernetes", "redis"]:
        assert good in kws


def test_memory_constrained_semantic_fallback_preserves_regression_bands(monkeypatch):
    import app.nlp.embeddings as emb
    from scripts.run_regression import build_canonical_sample_cvs
    from app.services.jd_parser import parse_job_description
    from app.services.scorer.engine import score_resume_against_jd
    import json
    from pathlib import Path

    monkeypatch.setenv("RENDER", "true")
    monkeypatch.setattr(emb, "_MODEL", None)
    monkeypatch.setattr(emb, "_MODEL_LOAD_FAILED", False)

    assert emb.get_embedding_model() is None
    labels_path = Path(__file__).resolve().parent.parent / "data" / "samples" / "jd_labels.json"
    jds = json.loads(labels_path.read_text(encoding="utf-8"))
    jd = parse_job_description(jds[0]["text"])
    cvs = {cv.filename: score_resume_against_jd(cv, jd) for cv in build_canonical_sample_cvs()}

    assert cvs["cv_01_strong_ml_engineer.json"].match_band == "strong"
    assert cvs["cv_01_strong_ml_engineer.json"].overall_score >= 75.0
    assert cvs["cv_04_keyword_stuffer.json"].match_band == "weak"
    assert cvs["cv_06_non_technical.json"].match_band == "weak"


def test_experience_scorer_merges_overlapping_intervals_and_ignores_bullets():
    resume = ParsedResume(
        work_experience=[
            WorkEntry(
                id="1",
                title="Engineer",
                company="Corp A",
                dates="Jan 2022 - Dec 2024",
                bullets=["Migrated legacy 2010 - 2015 analytics data."],
            ),
            WorkEntry(
                id="2",
                title="Consultant",
                company="Corp B",
                dates="Jan 2023 - Dec 2024",
                bullets=["Built dashboards."],
            ),
        ]
    )
    # Overlapping 2022-2024 and 2023-2024 should merge to 3.0 years, not 5.0 + 6.0
    yrs = estimate_years_of_experience(resume, reference_date=date(2026, 1, 1))
    assert yrs == 3.0, f"Expected merged tenure 3.0 yrs, got {yrs}"


def test_keyword_scorer_gives_project_evidence_credit():
    jd = JDFeatures(must_have_skills=["pytorch", "docker"])
    res_proj = ParsedResume(
        skills=["pytorch", "docker"],
        projects=[ProjectEntry(name="Vision App", technologies=["docker"], bullets=["Trained PyTorch CNN model."])],
        raw_text="Trained PyTorch CNN model. Docker.",
    )
    res_skills_only = ParsedResume(
        skills=["pytorch", "docker"],
        projects=[],
        raw_text="Skills: pytorch, docker",
    )
    m_proj, _, _ = score_keywords(res_proj, jd)
    m_list, _, _ = score_keywords(res_skills_only, jd)
    assert m_proj.score == 80.0
    assert m_list.score == 50.0


def test_education_scorer_recognizes_mtech_and_btech():
    jd = JDFeatures(education_required="Master")
    res = ParsedResume(education=[EduEntry(institution="Uni", degree="M.Tech in Data Science")])
    metric = score_education(res, jd)
    assert metric.score == 95.0  # 90.0 M.Tech + 5.0 meets Master requirement


def test_docx_and_txt_parsers_extract_projects_and_experience():
    buf = io.BytesIO()
    doc = Document()
    doc.add_paragraph("Alex Chen\nalex@example.com | 555-111-2222")
    doc.add_paragraph("EXPERIENCE")
    doc.add_paragraph("Backend Engineer | Acme | 2021 - 2024")
    doc.add_paragraph("- Built FastAPI services.")
    doc.add_paragraph("PROJECTS")
    doc.add_paragraph("ATS Engine | Python, Docker | 2024")
    doc.add_paragraph("- Implemented deterministic scoring.")
    doc.save(buf)

    parsed_docx = parse_docx_bytes(buf.getvalue(), filename="alex.docx")
    assert len(parsed_docx.work_experience) == 1
    assert len(parsed_docx.projects) == 1
    assert "python" in [t.lower() for t in parsed_docx.projects[0].technologies]

    client = TestClient(app)
    txt_bytes = (
        b"Alex Chen\nalex@example.com | 555-111-2222\n"
        b"EXPERIENCE\nBackend Engineer | Acme | 2021 - 2024\n- Built FastAPI services.\n"
        b"EDUCATION\nState University\nB.Tech Computer Science (2017 - 2021)\n"
    )
    resp = client.post("/api/parse", files={"file": ("alex.txt", txt_bytes, "text/plain")})
    assert resp.status_code == 200
    data = resp.json()
    assert len(data["work_experience"]) == 1
    assert len(data["education"]) == 1


def test_pdf_right_aligned_dates_and_layout_whitespace_parsed_cleanly():
    from app.services.parser.pdf_parser import parse_pdf_bytes

    layout_text = (
        "ALEX    CHEN\n"
        "San Francisco, CA | (555) 234-5678 | alex.chen@example.com\n\n"
        "WORK EXPERIENCE\n"
        "Senior Backend Engineer | CloudScale Systems                 2021 - Present\n"
        "- Built Python FastAPI microservices and REST APIs.\n\n"
        "EDUCATION\n"
        "University of California, Berkeley                             2015 - 2019\n"
        "Bachelor of Science in Computer Science\n\n"
        "TECHNICAL SKILLS\n"
        "AWS, Docker, Kubernetes, PostgreSQL, Redis, Linux, CI/CD, Flask, SQL, Microservices\n"
    )
    parsed = parse_pdf_bytes(layout_text.encode("utf-8"), filename="alex.pdf")
    assert parsed.contact.name == "ALEX CHEN"
    assert len(parsed.work_experience) == 1
    assert parsed.work_experience[0].title == "Senior Backend Engineer"
    assert parsed.work_experience[0].company == "CloudScale Systems"
    assert parsed.work_experience[0].dates == "2021 - Present"
    assert parsed.education[0].institution == "University of California, Berkeley"
    assert parsed.education[0].dates == "2015 - 2019"
    assert "python" in parsed.skills
    assert "rest api" in parsed.skills
