# Viva Preparation Guide — Adhiraj Das
**Role:** Tailoring and Export  
**Roll No:** `23010333009` | **Student Code:** `BWU/BTD/23/009`  
**Course / Capstone:** Generative AI & LLMs — Brainware University & Ardent Computech Pvt. Ltd. (Mentor: Mr. Mahendra Dutta)

---

## 1. Your 30-Second Opening Pitch
> *"I am Adhiraj Das, and I built the **Candidate Resume Tailoring and Export** pipeline for Noetrix. My module helps candidates upgrade weak passive bullets using Google's XYZ framing—either via Groq LLM or our 21 deterministic passive-opener rules—while enforcing a deterministic **Zero-Fabrication Validator** that mathematically rejects any invented numbers, unconfirmed skills, or reversed meanings. Once accepted via a word-level diff modal and live re-scored, candidates can export single-column ATS-safe PDFs across four ReportLab templates or download an audit report."*

---

## 2. Files & Modules You Own (Know Exact Names)
- **Tailoring & Zero-Fabrication Engine:** `noetrix/backend/app/services/improver.py`
  - `WEAK_OPENER_REPLACEMENTS` (21 deterministic regex rules)
  - `validate_bullet_rewrite()` (Zero-Fabrication Validator)
  - `is_non_bullet_line()`, `extract_numbers()`, `extract_number_words()`, `is_action_verb_word()`
  - `enhance_single_bullet()`, `tailor_resume_to_jd()` (`GROUNDED_MAPPINGS`)
- **Backend Routers & PDF Export:**
  - `noetrix/backend/app/routers/improver.py`: `POST /api/improve/bullet`, `POST /api/improve/tailor`
  - `noetrix/backend/app/services/pdf_generator.py`: `generate_resume_pdf()` (`classic`, `modern`, `compact`, `executive` ReportLab templates)
  - `noetrix/backend/app/routers/export.py`: `POST /api/export-pdf` (with CRLF/quote filename sanitization), `POST /api/export-csv`
- **Frontend Editor, Diff Modal & Client Audit PDF:**
  - `noetrix/frontend/app/candidate/editor/page.tsx`
  - `noetrix/frontend/components/candidate/DiffPreviewModal.tsx` (`renderWordLevelDiff`)
  - `noetrix/frontend/lib/export-pdf.ts` (`generateScoreReportPDF` using `jsPDF`)
- **Tests:** `tests/test_improver_validator.py`, `tests/test_templates.py`, `tests/test_ranker.py` (`test_export_pdf_sanitizes_content_disposition`, CSV injection tests)

---

## 3. Exact Logic & Guardrails (Know Every Check)

### A. Zero-Fabrication Validator (`validate_bullet_rewrite`)
Never trusts the LLM blindly. Every AI rewrite must pass **four deterministic checks** before reaching the UI:
1. **Non-Bullet Protection (`is_non_bullet_line`):** Rejects edits to headings (`WORK EXPERIENCE`), degrees (`B.Tech...`), certification labels, or tech-stack separator lines (`Flask · React · DistilBERT`).
2. **Strict Number & Metric Conservation (`extract_numbers` + `extract_number_words`):**
   - Extracts digits, percentages, currency (`$120k`), multipliers (`3x`), normalizes commas (`15,000` == `15000`), and maps English number words (`"four"` → `"4"`, ignoring idioms like `"one of"`).
   - **Rejects** both **invented numbers** (`rewrite_nums - orig_nums`) AND **dropped numbers** (`orig_nums - rewrite_nums`) AND altered number words (`"four"` → `"five"`).
3. **Unconfirmed Skill Verification:**
   - Scans `ALL_TAXONOMY_SKILLS` in the rewrite (`len > 2`, excluding `GENERIC_NON_SKILLS`).
   - If a skill appears in the rewrite that wasn't in the original bullet AND isn't in `candidate_skills` or `user_confirmed`, it is **rejected**.
4. **Meaning Polarity Guard (`MEANING_REVERSAL_PAIRS`):**
   - Blocks defensive verbs (`prevented`, `avoided`, `mitigated`, `eliminated`) from flipping into generative verbs (`engineered`, `caused`, `created`, `built`), and prevents `decreased/reduced` from flipping to `increased/boosted` or vice-versa.

### B. Rules-Based Fallback & Grounded Skill Bridging
- If a bullet already starts with a recognized `ACTION_VERB` (checked strictly via `ACTION_VERBS` / `ACTION_VERB_LEMMAS`, never loose suffix stripping so `"Did"` isn't confused with `"Directed"`), it is preserved untouched and nudges the user to add a real metric if missing.
- If `LLM_MODE=off` or Groq fails/gets rejected, `WEAK_OPENER_REPLACEMENTS` deterministically upgrades 21 passive openings (e.g., `"Worked on building ..."` → `"Built ..."`, `"Responsible for managing ..."` → `"Managed ..."`).
- **Grounded Skill Suggestions (`GROUNDED_MAPPINGS` in `tailor_resume_to_jd`):** Surfaces canonical JD skills only when verified via `word_boundary_match` in the resume's text (e.g., `DistilBERT` / `Hugging Face` → `transformers`; `FastAPI` / `Flask` → `rest api`)—preventing false substring matches like `"Robert"` matching `"bert"`.
- **Honest Score Gain:** `estimated_gain = round(max(0.0, after_score - original_score), 1)` computed by actually re-running `score_resume_against_jd()` on the tailored object.

### C. ATS-Safe PDF Export & Security
- **4 Single-Column ReportLab Templates (`pdf_generator.py`):** `classic`, `modern`, `compact`, `executive` — zero tables, zero multi-column floats, clean XML-escaped text, standard uppercase headings. Verified by `tests/test_templates.py`: all 4 re-parse through `pdf_parser.py` with `detected_columns == 1`, all 3 core sections found, `parse_confidence >= 0.85`, and 100% bullet/contact preservation.
- **Header & CSV Injection Hardening:**
  - `/api/export-pdf` sanitizes `Content-Disposition` filenames with regex (`[^a-zA-Z0-9_\-]`) to block CRLF header injection and quote escaping.
  - `/api/export-csv` runs `sanitize_csv_cell()` prefixing `' ` onto any cell starting with `=`, `+`, `-`, `@` so Excel/Sheets cannot execute formulas.

---

## 4. Tough Examiner Viva Q&A

**Q1: What happens when a user clicks "Tailor" or "Enhance Bullet" if they have zero numbers in their resume?**  
> *Noetrix refuses to fabricate fake numbers like "improved by 40%". Either the LLM rephrases the action verb cleanly while preserving zero metrics (verified by `validate_bullet_rewrite`), or our rules engine swaps weak passive openers (`Worked on building` → `Built`) and returns a rationale prompting the candidate to supply their own real metric (speedup %, dataset size, or accuracy).*

**Q2: How did you prevent the validator from rejecting valid reformatting like `15,000` → `15000` or failing on `"Robert"`?**  
> *In `extract_numbers()`, we normalize internal digit commas (`re.sub(r"(?<=\d),(?=\d)", "", c)`) so `15,000` and `15000` match cleanly. For skills like `"bert"` inside `"Robert"`, `tailor_resume_to_jd` and `validate_bullet_rewrite` use `word_boundary_match()` instead of Python `in` substring checks.*

**Q3: How do you guarantee your exported tailored PDF won't fail the very ATS parser you built?**  
> *We run a closed-loop round-trip test in `tests/test_templates.py`: we generate a PDF for each of the 4 ReportLab templates (`classic`, `modern`, `compact`, `executive`), feed those exact bytes back into `parse_pdf_bytes()`, and assert `detected_columns == 1`, `parse_confidence >= 0.85`, and 100% contact and bullet survival.*

**Q4: Why show a word-level Diff Preview Modal instead of auto-applying all changes?**  
> *Human-in-the-loop control is a core requirement. Even truthful rephrasing can alter tone or emphasis the candidate prefers. `DiffPreviewModal.tsx` computes word-level diffs, lets the candidate check or uncheck every individual bullet or skill suggestion, estimates the proportional score gain, and triggers a fresh deterministic `/api/score` recalculation only on accepted changes.*

**Q5: What frontend tailoring/export bugs did we fix before the presentation?**  
> *1) Fixed a stale-state closure in `editor/page.tsx` where `handleAcceptDiff` called `handleRescore()` before React flushed `setResume(updated)`, switching to `structuredClone` + passing `updated` directly to `handleRescore(updated)`. 2) Added line wrapping (`splitTextToSize`) and page-break pagination to `lib/export-pdf.ts` so long fixes don't clip off the right side of the A4 report.*

---

## 5. Individual Live Demo Checklist (2 Minutes)
1. From `/candidate/report`, click **Download PDF Report** (client-side `jsPDF` audit report) and then **Open AI Resume Editor**.
2. In `/candidate/editor`, click the sparkle button on a bullet with a weak opener (or edit a bullet to start with `"Worked on building ..."`), and click **Tailor Experience** to show the **Diff Preview Modal** with green/coral word-level diffs and checkboxes.
3. Click **Apply Selected**, watch **Live ATS Score** update, switch the template dropdown (`Modern Minimal` / `Classic Academic`), and click **Download PDF** to demonstrate ATS-safe single-column PDF export.
