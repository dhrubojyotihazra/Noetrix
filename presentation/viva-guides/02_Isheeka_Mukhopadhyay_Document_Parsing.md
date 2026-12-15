# Viva Preparation Guide — Isheeka Mukhopadhyay
**Role:** Document Parsing  
**Roll No:** `23010333041` | **Student Code:** `BWU/BTD/23/042`  
**Course / Capstone:** Generative AI & LLMs — Brainware University & Ardent Computech Pvt. Ltd. (Mentor: Mr. Mahendra Dutta)

---

## 1. Your 30-Second Opening Pitch
> *"I am Isheeka Mukhopadhyay, and I built the **Document Parsing Pipeline** in Noetrix. My module turns messy, unstructured PDF, DOCX, and plain-text resumes—and raw job descriptions—into clean, validated `ParsedResume` and `JDFeatures` data structures. It extracts contact info, sections, wrapped bullet points, graduation dates, and skills, while also detecting ATS layout hazards like multi-column sidebars and embedded tables that silently break real-world ATS software."*

---

## 2. Files & Modules You Own (Know Exact Names)
- **Parsers (`noetrix/backend/app/services/parser/`):**
  - `pdf_parser.py`: `parse_pdf_bytes()`, `detect_page_columns()`, `compute_parse_confidence()`
  - `docx_parser.py`: `parse_docx_bytes()`
  - `text_parser.py`: `parse_resume_text()`, `parse_experience_or_projects()`, `parse_education_entries()`, `parse_certifications()`
  - `file_parser.py`: `parse_resume_from_file()`
  - `contact_extractor.py`: `extract_contact_info()` (`EMAIL_RE`, `PHONE_RE`, `LINKEDIN_RE`, `GITHUB_RE`, `LOCATION_RE`)
  - `section_detector.py`: `SECTION_PATTERNS`, `classify_heading()`, `split_into_sections()`
- **JD & Hybrid Fallback:**
  - `noetrix/backend/app/services/jd_parser.py`: `parse_job_description()` (rules-based JD parser)
  - `noetrix/backend/app/genai/cv_extract.py`: `extract_cv_structure_hybrid()` (rules-first with AI fallback only when rules confidence is low)
- **Taxonomy & Token Boundaries:**
  - `noetrix/backend/app/nlp/skills_taxonomy.json` (136 canonical skills across 8 categories)
  - `noetrix/backend/app/nlp/tokenizer.py`: `word_boundary_match()`
- **Tests:** `tests/test_pdf_parser.py`, `tests/test_contact_extractor.py`, `tests/test_cv_extract.py`, `tests/test_parse_endpoint.py`, `tests/test_bugfixes.py`

---

## 3. Exact Technical Logic (How Your Code Actually Works)

### A. PDF Text & Layout Extraction (`pdf_parser.py`)
1. Opens PDF bytes in memory via `pdfplumber.open(io.BytesIO(file_bytes))` (no disk writes!).
2. Calls `page.extract_text(layout=True)` to preserve horizontal spacing and line structure.
3. **Table detection:** Calls `page.extract_tables()`; if non-empty, sets `has_tables = True` (causing `-10` pts in Format Health because legacy ATS parsers scramble table cells).
4. **Multi-column / Sidebar Detection (`detect_page_columns`):**
   - Extracts bounding-box word coordinates (`x0`, `x1`) via `page.extract_words()`.
   - Scans 7 candidate vertical gutter ratios across page width: `[0.28, 0.33, 0.40, 0.50, 0.60, 0.67, 0.72]` (covering standard `50/50` columns as well as `30/70` and `70/30` sidebars) with a `±3%` gutter band.
   - Flags `detected_columns = 2` if `< 5%` of words cross the gutter AND both left and right sides each contain `>= 15%` of total words.

### B. Section Segmentation & Wrapped Bullet Joining
- `section_detector.py` strips leading numbers/punctuation (e.g., `1. WORK EXPERIENCE:`) and matches lines `< 50` chars against regex `SECTION_PATTERNS` for `summary`, `experience`, `projects`, `education`, `skills`, `certifications`.
- In `parse_experience_or_projects`:
  - Matches role/project headers via `DATE_PATTERN` or separators (` | `, ` — `, ` – `, ` - `).
  - Recognizes bullets (`-`, `•`, `*`, `–`, `—`, `>`, `1.`, `(cid:...)`).
  - **Wrapped-line recovery:** Non-bullet continuation lines right after a bullet are appended to `current.bullets[-1]` so multi-line PDF bullets don't split into fake extra bullets (crucial for accurate Impact scoring!).
  - Extracts `ProjectEntry.technologies` from headers and `Tech Stack: ...` lines.

### C. Contact, Education & Skills Extraction
- `contact_extractor.py` scans the first `1500` chars for email, US/international phones (`+91 98765 43210`, `+1 (555) 012-3456`), LinkedIn, GitHub, and `City, State` locations (fixed so `LOCATION_RE` uses `[ \t]` instead of `\s`, never crossing newlines!).
- `text_parser.py` & `pdf_parser.py` strip graduation date ranges out of `EduEntry.degree` and store them cleanly in `EduEntry.dates`. Fixed degree regex to use `\b...\b` word boundaries so `"bs"`/`"ms"` never falsely match words like `"labs"` or `"systems"`.
- **Skills extraction:** Scans the `skills` section first using `word_boundary_match` (lookaround regex `(?<![a-zA-Z0-9])...(?![a-zA-Z0-9])` so `c++`, `c#`, `.net` match safely without needing `\w`). If `< 8` skills are found, falls back to scanning the full text.

### D. Nuanced `parse_confidence` (0.1 to 1.0)
Formula in `compute_parse_confidence()`:
- **40% Section Coverage:** `>=4` sections → `1.0`, `3` → `0.90`, `2` → `0.65`, `1` → `0.40`, `0` → `0.15`
- **35% Bullet Recovery:** `>=4` bullets → `1.0`, `>=2` → `0.80`, `1` → `0.60`, `0` → `0.20`
- **25% Contact Completeness:** `(name + email + phone present) / 3.0`

### E. Hybrid AI Parse Trigger (`cv_extract.py`)
- Rules parser ALWAYS runs first.
- Groq LLM extraction is triggered **only** if: `parse_confidence < 0.6`, OR a core section (`experience`, `education`, `skills`) is missing, OR `total_parsed_bullets > 3 * raw_bullet_markers`.
- Even then, LLM output passes fuzzy validation (`rapidfuzz >= 75` for company/institution, `>= 90` for bullets, year matching, word-boundary skill verification) and marks `provenance` per field (`'rules'` vs `'llm'`).

### F. Rules-Based JD Parser (`jd_parser.py`)
- Separates `must_have_skills` vs `nice_to_have_skills` via section headings and phrases like `"familiarity with"` / `"exposure to"`.
- Groups alternative requirements like `"FastAPI or Flask"` into a single requirement `"fastapi or flask"` so knowing either satisfies the must-have!
- Extracts `min_experience_years` allowing up to 5 words between `years` and `experience` (e.g., `"5+ years of software engineering experience"`).

---

## 4. Tough Examiner Viva Q&A

**Q1: Why use `pdfplumber` instead of `PyPDF2` or sending the whole PDF to GPT/LLM?**  
> *`PyPDF2` extracts raw character streams without reliable spatial coordinates, which breaks on multi-column layouts. `pdfplumber` exposes exact `(x0, x1)` word bounding boxes so we can both preserve reading layout and mathematically detect two-column/sidebar ATS hazards. Sending raw PDFs straight to an LLM would be slow, costly, non-deterministic, and expose unredacted PII.*

**Q2: How do you match skills like `C++`, `C#`, and `.NET` when standard `\b` regex word boundaries fail on symbols?**  
> *Standard `\b` only triggers between `\w` and `\W`, so `\bc\+\+\b` fails because `+` is `\W`. In `tokenizer.py`, `word_boundary_match` uses explicit alphanumeric lookarounds: `(?<![a-zA-Z0-9])escaped(?![a-zA-Z0-9])`. That matches `c++`, `c#`, and `.net` cleanly while still rejecting substrings inside `typescript` or `javascript`.*

**Q3: Why do two-column resumes hurt ATS systems, and how does Noetrix detect them?**  
> *Legacy parsers read left-to-right across the full page width, interleaving left-sidebar skills with right-column job dates. In `detect_page_columns()`, we sweep 7 vertical gutters across the page (28% to 72% width). If `< 5%` of words cross a gutter while both sides hold `>= 15%` of the page's words, we classify it as 2-column and warn the candidate in "What the ATS Sees" and Format Health.*

**Q4: How do you handle wrapped multi-line bullets in PDFs?**  
> *When a bullet wraps onto a second line without a leading `•` or `-`, naive line splitters count it as a new unquantified bullet—artificially lowering Impact score. Our parser checks if a non-bullet, non-header line immediately follows an active bullet and joins it onto `current.bullets[-1]`.*

**Q5: What happens if a candidate uploads a legacy `.doc` file or a scanned image PDF?**  
> *Legacy binary `.doc` is explicitly rejected at `/api/parse` with HTTP 400 and a clear message asking for `.docx`, `.pdf`, or `.txt`. For a scanned image PDF with zero selectable text, `raw_text` is minimal, triggering low word count (`< 150` words), low `parse_confidence`, and clear warnings in Format Health (OCR like Tesseract is a planned future extension).*

**Q6: What bug fixes did we apply to Parsing in the final polish?**  
> *1) Unified `pdf_parser.py` and `docx_parser.py` to reuse shared `text_parser.py` helpers (`parse_experience_or_projects`, `parse_education_entries`, `parse_certifications`, `extract_resume_skills`), eliminating duplicated logic and routing `/api/parse` `.txt` uploads through full `parse_resume_text()`. 2) Added right-aligned multi-space date splitting (`_split_header_parts` and institution date-stripping) and whitespace normalization in `contact_extractor.py` so PDF layouts like `"Senior Backend Engineer | CloudScale Systems   2021 - Present"` and `"ALEX    CHEN"` populate `company`, `dates`, `institution`, and `name` cleanly. 3) Scanned structured sections (`skills + experience + projects + summary`) for skills and tightened degree keyword detection with `\b...\b` boundaries.*

---

## 5. Individual Live Demo Checklist (2 Minutes)
1. Go to `/candidate/analyze`, drag and drop `presentation/demo/sample_resume_alex_chen.pdf`, select **Preset 1**, and click **Analyze & Generate Report**.
2. Scroll directly to **"What the ATS Sees"** on `/candidate/report`: show Extracted Name, Email, Layout Columns (`1 Column (Clean)`), Bullets Extracted, Sections Isolated, and `Extracted by: rules` (or `AI`) provenance badge.
3. Explain how clicking **Download PDF** in `/candidate/editor` produces a single-column PDF that passes our own parser test (`tests/test_templates.py`).
