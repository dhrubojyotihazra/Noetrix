# Noetrix — Complete Viva Architecture & Changelog Reference

Prepared for individual technical presentations (Dec 17). Every formula, weight, file path, and fix documented below reflects the exact running codebase.

---

## 1. End-to-End Architecture & Data Flow

Noetrix uses a **decoupled, stateless three-tier architecture**:
1. **Frontend (`noetrix/frontend/`, Next.js 15 + React 19 + Tailwind CSS, deployed on Vercel):**
   - **Candidate Door (`/candidate/analyze` → `/candidate/report` → `/candidate/editor`)**: Uploads PDF/DOCX/TXT + JD, shows 6-metric scorecard, grounded explanation, "What the ATS Sees" parser telemetry, interactive editor with XYZ bullet optimization, word-level diff modal, live re-scoring, and PDF export.
   - **Recruiter Door (`/recruiter/setup` → `/recruiter/upload` → `/recruiter/results`)**: Configures must-have skills, custom weights, and knockout cap; batch-parses up to 50 CVs; ranks deterministically with a 6-tier tie-breaker; exports RFC 4180 CSV.
   - **Privacy Posture**: Zero server database; browser state stays only in `sessionStorage` until the tab closes or the user clicks **Clear my data**.
2. **Backend (`noetrix/backend/`, FastAPI + Python 3.11+, deployed on Render via Docker):**
   - Endpoints: `/api/health`, `/api/llm/health`, `/api/parse`, `/api/parse-jd`, `/api/score`, `/api/explain`, `/api/rank`, `/api/improve/bullet`, `/api/improve/tailor`, `/api/export-csv`, `/api/export-pdf`.
   - Also wrapped as a 7-tool stdio **Model Context Protocol (MCP)** server (`app/mcp_server.py`, `mcp_server.py`).
3. **ML / NLP & Guardrailed GenAI Layer (`app/nlp/` + `app/genai/`):**
   - **Scoring is 100% deterministic math + local CPU embeddings**; the LLM never computes or alters a numeric score.

---

## 2. Exact Logic Inside Each Core Module (Viva Reference)

### A. Document Parsing (`app/services/parser/`)
- **PDF (`pdf_parser.py`), DOCX (`docx_parser.py`) & TXT (`text_parser.py`)**: All three parsers share unified extractors (`parse_experience_or_projects`, `parse_education_entries`, `parse_certifications`, `extract_resume_skills`). `pdfplumber` extracts layout-preserved text and tables and detects 2-column/sidebar layouts via `detect_page_columns()` across 7 vertical gutter ratios (`0.28..0.72`; flagged 2-column if `<5%` words cross the gutter and `>=15%` lie on each side). `_split_header_parts()` separates right-aligned date spans from work companies and institutions, while `parse_confidence` scores `0.40 * section_score + 0.35 * bullet_score + 0.25 * contact_score`.
- **Hybrid AI Parse Fallback (`app/genai/cv_extract.py`)**: Only invokes Groq if `parse_confidence < 0.6`, a core section (`experience`, `education`, `skills`) is missing, or parsed bullets exceed `3x` raw bullet markers. All LLM-extracted fields are verified with `rapidfuzz` (`>=90` partial ratio for bullets, `>=75` for companies, year verification, and word-boundary skill checks) and field-level `provenance` (`rules` vs `llm`) is recorded.

### B. NLP & Keyword Extraction (`app/nlp/`)
- **Taxonomy (`skills_taxonomy.json`)**: 136 canonical technical skills across 8 categories (`programming_languages`, `frontend`, `backend`, `databases`, `cloud_devops`, `ai_ml_data`, `security_systems`, `product_management`).
- **Synonyms (`synonyms.py`)**: Normalizes variants (e.g., `k8s -> kubernetes`, `postgres -> postgresql`, `amazon web services -> aws`, `natural language processing -> nlp`, `bert/distilbert -> transformers`) symmetrically and uses `word_boundary_match` (safe for `c++`, `c#`, `.net`).
- **TF-IDF Keyword Extraction (`tfidf.py`)**: Matches all taxonomy skills first (including `"rest apis" -> "rest api"`), then splits JD text by newlines/bullet/clause boundaries and scores unigrams/bigrams via `TfidfVectorizer` without pre-stripping stopwords (preventing non-adjacent words from fusing into synthetic bigrams), filtering against stopwords, `GENERIC_NON_SKILLS`, multi-part skill sub-fragments (`_matched_multiword_subfragments`), and POS/noun heuristics.

### C. Deterministic 6-Metric Scoring Engine (`app/services/scorer/`)
Weights auto-normalize to `1.0` (`engine.py`). Default weights: `30 / 20 / 20 / 10 / 10 / 10`.
1. **Hard-Skill Keyword Match (30%, `keyword_scorer.py`)**: Deduplicates JD `must_have_skills + nice_to_have_skills + keywords` (expanding `"X or Y"` groups). Placement weighting per skill:
   - `1.0x`: Work experience bullets
   - `0.8x`: Project bullets & technologies
   - `0.5x`: Standalone skills section (penalizes ungrounded skill lists)
   - `0.3x`: General raw text
2. **Semantic Narrative Fit (20%, `semantic_scorer.py` + `embeddings.py`)**: Lazy-loads `sentence-transformers/all-MiniLM-L6-v2` (384-d embeddings, first 400 words) on CPU, computes cosine similarity against JD text, and maps `[0.15, 0.65]` linearly to `[0, 100]` via `clamp((sim - 0.15) / 0.50) * 100`. Under `SEMANTIC_MODE=tfidf`, `RENDER=true`, or Linux cgroup `< 1.2 GB` RAM, it skips PyTorch/MiniLM (avoiding Render's 512 MB OOM `SIGKILL` HTTP 502 crash) and uses a calibrated unigram TF-IDF + baseline-subtracted `char_wb` (3–5) n-gram + domain-topic histogram cosine (`min(0.95, max(0.10, cos_uni * 0.95 + cos_char * 0.45 + (cos_topic ** 0.5) * 0.42 + 0.05))`), with token Jaccard emergency fallback.
3. **Experience Tenure & Action Verbs (20%, `experience_scorer.py`)**:
   - `60%` **Tenure**: Extracts `YYYY - YYYY/Present` spans from `work_experience` entries, merges overlapping month intervals so concurrent roles are not double-counted, and compares against `jd.min_experience_years`.
   - `40%` **Action Verbs**: Checks the first 3 words of each work bullet against 63 `ACTION_VERBS` (`30 + (ratio * 70)`).
4. **Education & Certifications (10%, `education_scorer.py`)**: Prestige-free degree tier (`PhD/Doctor`: 100, `Master/MBA/MS/M.Sc/M.Tech/MCA`: 90, `Bachelor/BS/B.Sc/BA/B.Tech/B.E/BCA`: 80, `Associate`: 60, `Diploma`: 50, base: 40), `+5` per certification (max `+15`), `+5` if meeting/exceeding `jd.education_required`. Institution name is ignored to prevent socioeconomic bias.
5. **Impact & Quantified Metrics (10%, `impact_scorer.py`)**: Evaluates work bullets against 10 `QUANTIFICATION_PATTERNS` (`%`, `$`, multipliers `3x`, scale user/request counts, verb+number, time metrics, rankings, comma-thousands). Score = `30 + min(1.0, (quant_ratio / 0.40)) * 70` (100 at `>=40%` quantified bullets).
6. **Format & ATS Health (10%, `format_scorer.py`)**: Starts at `100`, deducts `-15` per missing essential section (`experience`, `education`, `skills`), `-10` missing email, `-5` missing phone, `-15` multi-column layout, `-10` tables, `-20` `<150` words or `-10` `>1500` words (floor `10.0`).
- **50% Soft Knockout Cap & Match Bands (`engine.py`)**: Every `must_have_skill` must have both a keyword match AND contextual evidence outside the standalone `skills` list. If `< 50%` (`coverage_ratio < 0.50`) are satisfied and `raw_composite > 50.0`, the overall score is capped at `50.0` and `match_band` is forced to `"weak"`. Otherwise: `>= 75.0` → `"strong"`, `>= 50.0` → `"moderate"`, `< 50.0` → `"weak"`.

### D. Recruiter Batch Ranking & CSV Security (`ranker.py`)
- Sorts candidates deterministically by: `(-overall_score, -must_have_coverage, -keyword_match, -experience, -impact, fifo_index)`.
- Exports 11-column RFC 4180 CSV with formula-injection neutralization (`'` prefix before leading `=`, `+`, `-`, `@`).

### E. Guardrailed GenAI, PII Redaction & Zero-Fabrication (`app/genai/` + `improver.py`)
- **Groq Adapter (`llm.py`)**: `temperature=0`, `LLM_TIMEOUT=20s`, `Semaphore(3)` concurrency cap, SHA-256 cache (256 entries, 1h TTL), strict JSON schema with `json_object` fallback, bounded 429 & JSON-repair retries, never logs CV/JD text or keys.
- **PII Redactor (`redact.py`)**: Replaces emails (`[EMAIL]`), URLs (`[LINK]`), phone numbers (`[PHONE]`, preserving year ranges like `2021-2023`), candidate name tokens (`[NAME]`), and drops demographic lines (DOB, gender, marital status, nationality, passport) before calling Groq.
- **Zero-Fabrication Validator (`validate_bullet_rewrite` in `improver.py`)**: Deterministically rejects any LLM bullet rewrite that adds new numbers/metrics, drops existing numbers, alters number-words, injects unconfirmed taxonomy skills, reverses verb polarity (e.g., `Prevented` → `Engineered`), or modifies non-bullet lines. Falls back cleanly to 21 deterministic `WEAK_OPENER_REPLACEMENTS` when `LLM_MODE=off` or an AI rewrite is rejected.

---

## 3. Summary of Bugs Fixed & Codebase Cleanup Performed

### Folder & File Cleanup
- **Removed unnecessary/contextual files**: Deleted gitignored `references/` (~640 MB of 5 cloned inspiration repos), old Oct 10 planning files (`Hybrid ATS App PRD.md`, `Hybrid ATS App Agent Prompts (One-Day Build).md`), duplicate archive (`Noetrix_Report_Package.zip`), broken `scratch/verify_all.py`, one-off report/screenshot scripts (`scripts/`), root duplicates (`noetrix/README.md`, `noetrix/THIRD_PARTY_NOTICES.md`, root `.env`, `.env.example`, `logo.png`, `favicon.png`, root `public/`), unused frontend components/assets (`InteractiveCursor.tsx`, `keyword-highlighter.ts`, unused `logo.png`/`footer-logo.*`), and the unrelated mock `/dashboard` prototype (`app/dashboard/page.tsx`, `public/dashboard.html`, `docs/dashboard_inspiration.html`, plus removed `/dashboard` from `sitemap.xml` and `llms.txt`).
- **Organized clean folders** (while keeping `noetrix/backend` & `noetrix/frontend` paths intact for `vercel.json` and `render.yaml`):
  - `docs/report/`: Final Master Report (`.pdf`, `.docx`, `.html`), `assets/`, `diagrams/`
  - `docs/guides/`: `APP_WORKFLOW_WALKTHROUGH.md`, `DESIGN_SYSTEM.md`, `genai-groq.md`, `tailoring-design.md`, `template-ats-tests.md`
  - `docs/screenshots/` & `docs/linkedin_assets/`
  - `presentation/`: Pitch deck, speaker script, Dhrubo's Q&A guide, `study-materials/` (5 teammate PDFs), and `demo/sample_resume_alex_chen.pdf`.

### Backend Bugs Fixed
1. **Eliminated Cross-Bullet Junk Keywords & Sklearn Warning (`app/nlp/tfidf.py`)**: Split JD text by line/clause boundaries before TF-IDF and stopped pre-stripping stopwords inside `TfidfVectorizer`, eliminating synthetic cross-line/cross-stopword junk bigrams (e.g., `"proven building"`, `"queries improve"`, `"postgresql proven"`, `"latency collaborate"`) and fixing the sklearn `UserWarning`.
2. **Symmetric Synonyms & False-Positive Removal (`app/nlp/synonyms.py`)**: Removed bidirectional cycles (`aws`/`amazon web services`, `nlp`/`natural language processing`, `transformers`/`hugging face`) so terms normalize to a single canonical token, and removed `"cv": "computer vision"` so `"CV"` in a resume never falsely awards Computer Vision.
3. **Merged Overlapping Work Tenures (`app/services/scorer/experience_scorer.py`)**: Replaced naive sum-of-months (including bullet text) with interval merging over work dates/headers so overlapping internships/jobs and historical years in bullets no longer inflate experience.
4. **Project Evidence Weighting (`app/services/scorer/keyword_scorer.py`)**: Added `0.8x` placement credit for skills demonstrated in `projects` bullets/technologies (between `1.0x` experience bullets and `0.5x` skills list).
5. **B.Tech / M.Tech & Degree Boundary Matching (`education_scorer.py`, `text_parser.py`)**: Added `m.tech`, `mtech`, `btech`, `b.sc`, `m.sc`, `bca`, `mca` to `DEGREE_HIERARCHY` and switched degree keyword detection in `text_parser.py` to word-boundary regex (preventing `"bs"`/`"ms"` from substring-matching `"labs"`/`"systems"`).
6. **Unified PDF/DOCX/TXT Parsers, Right-Aligned Header Dates & MCP Ranker (`pdf_parser.py`, `docx_parser.py`, `text_parser.py`, `contact_extractor.py`, `routers/parse.py`, `mcp_server.py`)**: Consolidated all three resume parsers onto shared `text_parser.py` extractors (`extract_resume_skills` across `skills + experience + projects + summary`), split right-aligned date spans off work companies and education institutions via `_split_header_parts()`, normalized multi-space contact names, routed `/api/parse` `.txt` uploads through `parse_resume_text()`, and updated `mcp_server.py:rank_resumes()` to use `rank_resumes_batch()`'s 6-tier tie-breaker and `estimate_years_of_experience()`.
7. **Render 512 MB OOM Prevention & Calibrated Semantic Fallback (`app/nlp/embeddings.py`, `render.yaml`)**: Detected that Render's 512 MB free tier killed `uvicorn` (`SIGKILL` -> HTTP `502` on `/api/score` & `/api/rank`) when downloading/loading PyTorch + `all-MiniLM-L6-v2`. Added `SEMANTIC_MODE` (`auto`/`minilm`/`tfidf`), `RENDER=true` and cgroup `<1.2 GB` memory detection, plus calibrated unigram TF-IDF + baseline-subtracted `char_wb` (3–5) + coarse domain-topic histogram cosine fallback so Render preserves regression bands reliably in `< 50 ms` while local machines continue running full MiniLM. Also set `USE_TF=0` / `TRANSFORMERS_NO_TF=1` to skip TensorFlow import.

### Frontend Bugs Fixed
1. **Broken CTA Link (`app/page.tsx`)**: Fixed `/candidate/setup` → `/candidate/analyze`.
2. **Stale Closure & State Mutation (`app/candidate/editor/page.tsx`)**: Cloned state cleanly via `structuredClone` and passed the updated resume directly into `handleRescore(updated)` after accepting tailoring diffs, plus added user-visible error banners across editor actions.
3. **Client PDF Overflow (`lib/export-pdf.ts`)**: Added `splitTextToSize()` line wrapping and automatic pagination so long metric rationales and priority fixes never clip off A4 pages.
4. **Report Fixes & Error Feedback (`app/candidate/report/page.tsx`, `app/recruiter/setup/page.tsx`, `app/recruiter/upload/page.tsx`)**: Displayed `explanation.fixes` in the report, added visible error alerts on JD auto-extract and batch ranking failures, passed `education_required` in recruiter JD payloads, and aligned UI copy in `recruiter/setup` and `how-scoring-works` with exact backend rules (`< 50%` soft knockout rule and `1.0 / 0.8 / 0.5 / 0.3` placement weights).
