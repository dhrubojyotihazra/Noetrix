# Noetrix — Complete Team Viva, Architecture & Slide Sync Reference

Master reference aligned to BOTH the **10-slide Brainware Industrial Internship PPT (`PROJ-CSD781`, 17 Jul – 26 Oct 2026)** and the **live verified repository (`main`)**.

---

## 1. Team Roles & Exact Copy-Paste Slide Metadata

| Member | Roll No. | Student Code | Role (Title Page & Slide 8) | Primary Guide |
| :--- | :--- | :--- | :--- | :--- |
| **Dhrubojyoti Hazra** | `23010333015` | `BWU/BTD/23/015` | Architecture and Deployment (Lead) | [01_Dhrubojyoti_Hazra_Architecture_and_Deployment.md](file:///c:/Users/HP/Desktop/dhruv/Noetrix/presentation/viva-guides/01_Dhrubojyoti_Hazra_Architecture_and_Deployment.md) |
| **Isheeka Mukhopadhyay** | `23010333041` | `BWU/BTD/23/042` | Document Parsing | [02_Isheeka_Mukhopadhyay_Document_Parsing.md](file:///c:/Users/HP/Desktop/dhruv/Noetrix/presentation/viva-guides/02_Isheeka_Mukhopadhyay_Document_Parsing.md) |
| **Samprikta De** | `23010333055` | `BWU/BTD/23/056` | Scoring and Ranking | [03_Samprikta_De_Scoring_and_Ranking.md](file:///c:/Users/HP/Desktop/dhruv/Noetrix/presentation/viva-guides/03_Samprikta_De_Scoring_and_Ranking.md) |
| **Adhiraj Das** | `23010333009` | `BWU/BTD/23/009` | Tailoring and Export | [04_Adhiraj_Das_Tailoring_and_Export.md](file:///c:/Users/HP/Desktop/dhruv/Noetrix/presentation/viva-guides/04_Adhiraj_Das_Tailoring_and_Export.md) |
| **Tiyasha Baidya** | `23010333025` | `BWU/BTD/23/025` | GenAI, Privacy and Fairness | [05_Tiyasha_Baidya_GenAI_Privacy_and_Fairness.md](file:///c:/Users/HP/Desktop/dhruv/Noetrix/presentation/viva-guides/05_Tiyasha_Baidya_GenAI_Privacy_and_Fairness.md) |

**Mentor & Host:** Mr. Mahendra Dutta · Ardent Computech Pvt. Ltd. · Brainware University Dept. of CSE (CS & DS).

---

## 2. 10-Slide Internship Deck vs Live Codebase Verification Matrix

Every teammate MUST know these exact updates when answering examiner questions:

1. **Slide 3 (`400+ technical skills`) -> Live Repo (`skills_taxonomy.json` + `synonyms.py` + `tfidf.py`):**
   - `skills_taxonomy.json` contains **136 canonical technical skills** across **8 categories**, mapped with **42 synonym pairs** (`SYNONYM_MAP`) plus dynamic clause-level TF-IDF noun phrase extraction (`extract_jd_keywords()`).
2. **Slide 5 (`Next.js 14 / React 18`) -> Live `package.json`:**
   - Deployed frontend runs **Next.js `15.1.12` + React `19.0.0`** + Tailwind CSS `3.4.17` on Vercel.
3. **Slides 5, 7, 8 (`Groq LLaMA 3.3 70B`) -> Live `render.yaml` & `/api/llm/health`:**
   - Default configured Groq model in `render.yaml` and `app/genai/llm.py` is **`openai/gpt-oss-20b`** (`LLM_MODEL` env-configurable). Live Render deploys with `LLM_MODE=off` fallback unless `LLM_MODE=on` + `GROQ_API_KEY` are added to Render Dashboard secrets.
4. **Slide 5 (`Bounded GenAI` shown on bullet branch) -> All 4 Actual GenAI Sites:**
   - `app/genai/llm.py` (`complete_json` + `redact.py`) backs **4 guarded tasks**: `cv_extract.py` (low-confidence hybrid parse recovery), `jd_extract.py` (JD skill nuance parsing), `explain.py` (grounded explanation over numeric/keyword facts), and `improver.py` (Google XYZ bullet rewriting).
5. **Slides 5, 6, 8 (`MiniLM-L6-v2`) -> Render Free-Tier 512 MB Mode:**
   - Local runs load `sentence-transformers/all-MiniLM-L6-v2` (`384-d`). In memory-constrained Render (`512 MB`, `RENDER=true` or `SEMANTIC_MODE=tfidf`), `embeddings.py` skips PyTorch to avoid `SIGKILL` (`HTTP 502`) and runs calibrated unigram TF-IDF + baseline-subtracted char (3–5) n-gram + domain-topic cosine (`cos_uni * 0.95 + cos_char * 0.45 + (cos_topic ** 0.5) * 0.42 + 0.05`).
6. **Slide 7 (`Skills: 0.8x / General: 0.5x`) -> Live `keyword_scorer.py`:**
   - Actual implemented placement weights: **`1.0x` work bullets · `0.8x` project bullets & tech · `0.5x` standalone skills section · `0.3x` general text**.
7. **Slide 8 (`42 automated tests passed`) -> Current Verified Verification Totals:**
   - **`86 / 86` `pytest` tests** pass across 13 test files (`tests/`).
   - `scripts/run_regression.py` passes all canonical & 30-CV batch assertions in **both** default MiniLM (`75.6%` strong CV) and `RENDER=true` fallback (`75.6%` strong CV) modes.
   - `scripts/eval_genai.py` (`LLM_MODE=off`) achieves **92.5% Precision / 87.8% Recall / 90.1% F1** across 6 JDs and **0 / 20** post-validation hallucinations.

---

## 3. Unified Pre-Viva Bug Fixes Summary (Codebase Audit)

- **Workspace Cleanup & Organization:** Removed ~640 MB of reference clones (`references/`), draft PRDs/zips, unused `/dashboard` mock prototype, dead components, and organized docs/report/guides/screenshots/presentation cleanly while keeping `noetrix/backend` & `noetrix/frontend` paths intact for Vercel/Render.
- **NLP & Scoring (`tfidf.py`, `synonyms.py`, `experience_scorer.py`, `keyword_scorer.py`, `education_scorer.py`, `embeddings.py`):** Eliminated cross-bullet synthetic bigrams and multi-word skill sub-fragment leaks (`_matched_multiword_subfragments`), mapped `"rest apis" -> "rest api"`, removed synonym cycles and false positive `"cv" -> "computer vision"`, merged overlapping work intervals without scanning bullets, added `0.8x` project credit and `B.Tech/M.Tech` tiers, and built the OOM-proof Render semantic fallback.
- **Document Parsing (`contact_extractor.py`, `text_parser.py`, `pdf_parser.py`, `docx_parser.py`, `routers/parse.py`):** Unified PDF/DOCX/TXT onto shared extractors, fixed multi-space contact names (`"ALEX CHEN"`), split right-aligned date spans cleanly off companies and institutions (`_split_header_parts()`), extracted skills across `skills + experience + projects + summary`, tightened degree word-boundary checks, and synced MCP `rank_resumes()` to `rank_resumes_batch()`.
- **Frontend (`page.tsx`, `editor/page.tsx`, `report/page.tsx`, `recruiter/*`, `export-pdf.ts`, `TeamShowcasePro.tsx`):** Fixed broken `/candidate/setup` CTA link, synced landing page team roles, cloned resume state cleanly before live re-scoring, rendered `explanation.fixes`, paginated client PDF exports (`splitTextToSize`), passed `education_required` in recruiter JD setup, and surfaced clear error banners.
