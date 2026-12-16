# Viva & Presentation Study Guide — Isheeka Mukhopadhyay
**Role:** Document Parsing  
**Roll No.:** `23010333041` | **Student Code:** `BWU/BTD/23/042`  
**Course:** Industry Internship on Generative AI and Large Language Models (`PROJ-CSD781`) — B.Tech CSE (Data Science)  
**Institution & Host:** Brainware University (Dept. of CSE — Cyber Security & Data Science) · Ardent Computech Pvt. Ltd. (`17 Jul – 26 Oct 2026`, Mentor: **Mr. Mahendra Dutta**)  
**Live Deployment:** Frontend `https://noetrix-virid.vercel.app/` · Backend `https://noetrix-api.onrender.com/docs` · Repo `https://github.com/dhrubojyotihazra/Noetrix`

---

## 1. Your Exact PPT Edits (10-Slide Internship Deck)

Before presenting, edit **only two places** in the shared 10-slide presentation template:

- **Slide 1 (Cover):** Change the presenter line to:  
  `Isheeka Mukhopadhyay • BWU/BTD/23/042 • Roll No. 23010333041`
- **Slide 8 (`Implementation & my role` box):** Replace the box text with:  
  > **My documented role:** Document Parsing & Layout Analysis.  
  > **Stack:** Python · FastAPI · pdfplumber · python-docx · Regex & Taxonomy Matching · `rapidfuzz` Hybrid Recovery (`openai/gpt-oss-20b`).  
  > **Deployment:** Vercel frontend + Render API (`/api/parse`, `/api/parse-jd`, "What the ATS Sees").

---

## 2. Format Strategy: Group vs Individual Presentation

- **If presented together (Official Group Flow):** After Adhiraj finishes `Slides 1–3`, you hold **Turn 2 (`Slide 4` — Candidate & Recruiter Experience)**, highlighting PDF/DOCX/TXT parsing, `"What the ATS Sees"`, column/table checks, and 50-CV ingestion, handing off cleanly to **Dhrubojyoti** for System Architecture (`Slide 5`).
- **If presented individually:** Deliver **all 10 slides end-to-end (~6–7 minutes)** using the script below, giving **Slide 8 (`Implementation & my role`)** your strongest deep dive into layout detection, wrapped bullet joining, and why parsing uses rules first with AI only as a verified fallback.

---

## 3. Slide-by-Slide Individual Presentation Script (10 Slides)

- **Slide 1 — Cover (`20s`):** *"Good morning/afternoon everyone. I am Isheeka Mukhopadhyay (`BWU/BTD/23/042`), and today I am presenting **Noetrix** — our explainable resume screening and tailoring platform built during our industrial internship at Ardent Computech Pvt. Ltd. under Mr. Mahendra Dutta."*
- **Slide 2 — Index (`10s`):** *"We will cover the hiring problem and internship objectives, our Candidate and Recruiter portals, system architecture, deterministic scoring math, GenAI safety guardrails, empirical results including my document parsing work, and references."*
- **Slide 3 — Internship & Project Context (`35s`):** *"Traditional ATS scanners break silently before scoring even starts—especially on two-column layouts, tables, and unconventional formatting—leaving applicants rejected without feedback, while raw LLMs hallucinate facts. Noetrix solves this by turning opaque filtering into verifiable, evidence-backed extraction and scoring across PDF, DOCX, and plain text."*
- **Slide 4 — Candidate & Recruiter Experience (`40s`):** *"Noetrix serves both sides through a single scoring core. Candidates upload a resume, inspect 'What the ATS Sees' so they can spot parsed sections, layout warnings, and missing skills immediately, and refine bullets. Recruiters configure requirements, batch-upload up to 50 resumes, review dossiers, and export shortlists."*
- **Slide 5 — System Architecture & Process Flow (`45s`):** *"On the main flow, Next.js submits files to our stateless FastAPI `/api/parse` layer, producing structured `ParsedResume` entities fed to the six-metric deterministic core and local NLP engine. On the bounded GenAI side, any optional AI recovery or bullet rewrite must pass PII redaction and deterministic validation."*
- **Slide 6 — Explainable Scoring & Soft Knockout (`45s`):** *"Because clean parsing feeds clean features downstream, our six dimensions—Keyword Match (`30%`), Semantic Fit (`20%`), Experience (`20%`), prestige-free Education (`10%`), Impact (`10%`), and Format Hygiene (`10%`)—rely directly on accurately separated bullets, degrees, dates, and column telemetry, gated by the `50%` contextual Must-Have Knockout."*
- **Slide 7 — Trust, Safety & Privacy Guardrails (`40s`):** *"Skills proven inside work/project bullets outweigh ungrounded skills lists; any GenAI bullet rewrite is scrubbed of PII and checked by the Zero-Fabrication Validator; and recruiters get a stable six-tier ranking with full browser-only privacy."*
- **Slide 8 — Results & Conclusion + YOUR ROLE (`60s` — SPOTLIGHT):** *"Across `2,000` evaluation runs, Noetrix scored with `0.000` variance, `42.4 ms` core latency, and `0.892 s` per 20-CV batch. In **my specific role — Document Parsing**, I built the unified `PDF / DOCX / TXT` ingestion pipeline using `pdfplumber`, `python-docx`, and shared extractors in `text_parser.py`. Using `pdfplumber` word coordinates (`x0`, `x1`), I built 7-gutter multi-column/sidebar detection (`<5%` gutter crossings with `>=15%` words per side) and table detection, wrapped multi-line bullet joining, right-aligned company/date splitting, `c++`/`c#`/`.net` boundary matching across 136 taxonomy skills, and a guarded hybrid fallback that invokes Groq only when `parse_confidence < 0.6` and verifies every AI-extracted bullet/company with `rapidfuzz`."*
- **Slide 9 — References (`10s`):** *"Our design draws from Sentence-BERT (`2019`), scikit-learn (`2011`), `all-MiniLM-L6-v2`, plus Next.js, FastAPI, Groq, Mermaid, and ReportLab."*
- **Slide 10 — Thank You (`10s`):** *"Thank you. Our deployed web app, API documentation, and repository are available for live demo and questions."*

---

## 4. "Use of AI" Defense for Document Parsing (Vital for `PROJ-CSD781`)

Examiners often ask: *"This is a Generative AI course—why didn't you just pass every PDF/DOCX directly into Groq/GPT to parse JSON?"* Answer confidently with these 4 engineering reasons:

1. **Spatial Layout Blindness of LLMs:** Pure LLM parsing on raw extracted text cannot see bounding-box coordinates (`x0`, `x1`, embedded tables) required to warn candidates about 2-column ATS hazards (`detect_page_columns()`). Only `pdfplumber` geometry measures page gutters mathematically.
2. **Latency, Rate Limits & Batch Cost:** Recruiter batch mode uploads up to 50 resumes in seconds. Sending 50 full multi-page resumes to Groq would trigger HTTP 429 rate limits and minutes of latency; rules parse a typical resume in milliseconds offline.
3. **Zero Unredacted PII Exposure:** Deterministic extraction runs cleanly first **without shipping names, emails, or phones off-server**.
4. **Targeted AI Where Rules Actually Struggle (`cv_extract.py` & `jd_extract.py`):**
   - **CV Hybrid Trigger (`cv_extract.py`):** If a non-standard resume scores `parse_confidence < 0.6`, misses a core section (`experience`/`education`/`skills`), or produces broken bullet splits (`>3x` bullet markers), we send **PII-redacted text** to Groq—and **still verify every field** (`rapidfuzz >= 90` for bullets, `>= 75` for company/institution, regex year checks, word-boundary skill verification) before stamping `provenance = "llm"` vs `"rules"`.
   - **JD Extraction (`jd_extract.py`):** Groq optionally extracts implicit/contextual JD skills and validates every returned skill against raw JD text before normalizing synonyms (`92.5%` precision / `87.8%` recall / `90.1%` F1 in rules baseline).

---

## 5. Slide-vs-Code Consistency Cheat Sheet (Quick Viva Defense)

- **Slide 3 (`400+ technical skills`):** Live [skills_taxonomy.json](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/nlp/skills_taxonomy.json) contains **136 canonical skills** across 8 categories + **42 synonym mappings** (`synonyms.py`), augmented dynamically by `extract_jd_keywords()` TF-IDF noun phrases on any JD.
- **Slide 5 (`Next.js 14` / `LLaMA 3.3 70B`):** Live frontend runs **Next.js `15.1.12` / React `19`**, and `render.yaml` configures Groq **`openai/gpt-oss-20b`** (`LLM_MODE` toggleable; Render currently uses deterministic fallback unless enabled in env).
- **Slide 7 (`Skills 0.8x / General 0.5x`):** Actual `keyword_scorer.py` implements **`1.0x` work bullets · `0.8x` project bullets/tech · `0.5x` standalone skills · `0.3x` general text**.
- **Slide 8 (`42 tests`):** Current repo passes **`86 / 86` `pytest` tests** across 13 files.

---

## 6. Modules You Own & Key Technical Facts

- **Parsers (`noetrix/backend/app/services/parser/`):**
  - [pdf_parser.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/services/parser/pdf_parser.py): `parse_pdf_bytes()`, `detect_page_columns()` (scans 7 vertical gutter ratios `0.28..0.72` with `±3%` band; flags 2-column if `<5%` words cross gutter and `>=15%` lie on each side), `compute_parse_confidence()`.
  - [text_parser.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/services/parser/text_parser.py): Shared engine for PDF/DOCX/TXT (`_split_header_parts()` separates right-aligned date spans from company/project names; joins wrapped multi-line bullets onto `current.bullets[-1]`; extracts project tech stacks; `deg_pattern` word-boundary degree match; strips graduation dates out of degrees AND institutions; `extract_resume_skills()` across `skills + experience + projects + summary`).
  - [docx_parser.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/services/parser/docx_parser.py) & [contact_extractor.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/services/parser/contact_extractor.py): Extracts DOCX paragraphs + tables cleanly via shared extractors; fixes international phone spacing, multi-space name normalization (`"ALEX    CHEN"` -> `"ALEX CHEN"`), and newline-safe `LOCATION_RE` (`[ \t]` not `\s`).
  - [section_detector.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/services/parser/section_detector.py): Maps headings (`< 50` chars) across 6 canonical keys (`summary`, `experience`, `projects`, `education`, `skills`, `certifications`).
- **Token Boundaries & Hybrid Fallback:** [tokenizer.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/nlp/tokenizer.py) (`word_boundary_match`), [jd_parser.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/services/jd_parser.py), [cv_extract.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/genai/cv_extract.py).
- **`parse_confidence` Weight Formula:** `0.40 * section_score + 0.35 * bullet_score + 0.25 * contact_score` (clamped `[0.1, 1.0]`).

---

## 7. Tough Examiner Viva Q&A

**Q1: Why `pdfplumber` instead of `PyPDF2` or OCR on every upload?**  
> *`PyPDF2` only dumps character streams without reliable spatial coordinates. `pdfplumber` preserves reading layout (`layout=True`), detects tables (`extract_tables()`), and gives `(x0, x1)` word boxes so `detect_page_columns()` catches 2-column/sidebar ATS hazards. Running OCR on every digital PDF would add seconds of CPU/RAM latency unnecessarily.*

**Q2: How do you match symbols like `C++`, `C#`, and `.NET` when Python `\b` word boundaries fail?**  
> *Standard `\b` fails around non-word punctuation like `+` or `.`. In `tokenizer.py`, `word_boundary_match()` uses explicit alphanumeric lookarounds: `(?<![a-zA-Z0-9])escaped(?![a-zA-Z0-9])`. That matches `c++`, `c#`, and `.net` cleanly while rejecting `"java"` inside `"javascript"`.*

**Q3: Why is wrapped multi-line bullet joining essential for downstream scoring?**  
> *In PDFs, one long bullet often wraps onto 2–3 visual lines without repeating the `•`. Counting wrapped continuation lines as separate bullets would artificially halve the candidate's Impact ratio (metric-backed bullets divided by total bullets). Checking non-bullet continuation lines after an open bullet preserves true bullet counts.*

**Q4: How does your JD parser distinguish Must-Have vs Nice-to-Have skills and `"X or Y"` groups?**  
> *`jd_parser.py` tracks section headers (`requirements`/`must have` vs `preferred`/`nice to have`/`familiarity with`) and uses `group_or_skills()` to bundle patterns like `"FastAPI or Flask"` into a single group so knowing either framework satisfies the requirement.*

**Q5: What parsing bugs did you uncover and fix right before the final demo?**  
> *1) Unified PDF, DOCX, and TXT (`/api/parse` `.txt` path) onto shared helpers in `text_parser.py` so DOCX and TXT also extract projects, technologies, and certifications. 2) Fixed right-aligned PDF role/institution lines (e.g., `"Senior Backend Engineer | CloudScale Systems   2021 - Present"`) via `_split_header_parts()` and collapsed multi-space contact names (`"ALEX CHEN"`). 3) Fixed `"bs"`/`"ms"` degree substring collisions on words like `"labs"`/`"systems"`, and scanned experience/projects/summary alongside the skills block so PDF kerning quirks never drop proven skills like `python`.*

---

## 8. Live Demo Plan (`2 Minutes`)

1. Upload [sample_resume_alex_chen.pdf](file:///c:/Users/HP/Desktop/dhruv/Noetrix/presentation/demo/sample_resume_alex_chen.pdf) + **Preset 1** on `/candidate/analyze` -> click **Analyze & Generate Report**.
2. On `/candidate/report`, scroll to **"What the ATS Sees"** -> point out clean contact (`ALEX CHEN`), company/date split (`CloudScale Systems`, `2021 - Present`), single-column flag (`1 Column (Clean)`), sections detected, and `Extracted by: rules` provenance badge.
