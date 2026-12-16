# Viva & Presentation Study Guide — Adhiraj Das
**Role:** Tailoring and Export  
**Roll No.:** `23010333009` | **Student Code:** `BWU/BTD/23/009`  
**Course:** Industry Internship on Generative AI and Large Language Models (`PROJ-CSD781`) — B.Tech CSE (Data Science)  
**Institution & Host:** Brainware University (Dept. of CSE — Cyber Security & Data Science) · Ardent Computech Pvt. Ltd. (`17 Jul – 26 Oct 2026`, Mentor: **Mr. Mahendra Dutta**)  
**Live Deployment:** Frontend `https://noetrix-virid.vercel.app/` · Backend `https://noetrix-api.onrender.com/docs` · Repo `https://github.com/dhrubojyotihazra/Noetrix`

---

## 1. Your Exact PPT Edits (10-Slide Internship Deck)

Before presenting, edit **only two places** in the shared 10-slide presentation template:

- **Slide 1 (Cover):** Change the presenter line to:  
  `Adhiraj Das • BWU/BTD/23/009 • Roll No. 23010333009`
- **Slide 8 (`Implementation & my role` box):** Replace the box text with:  
  > **My documented role:** Guardrailed Bullet Tailoring & ATS Export.  
  > **Stack:** Python · FastAPI · Zero-Fabrication Validator · Groq (`openai/gpt-oss-20b`) + 21 XYZ Rules · Next.js Editor · ReportLab / jsPDF.  
  > **Deployment:** Vercel frontend (`/candidate/editor`) + Render API (`/api/improve/*`, `/api/export-pdf`).

---

## 2. Format Strategy: Group vs Individual Presentation

- **If presented together (Official Group Flow — One Turn Each, Whole Slides Only):** **You open the presentation in Turn 1 (`Slides 1, 2, 3` whole slides)**—introducing the 5-member roster, mentor, roadmap, and 4 hiring problems (spotlighting Problem 4 / Objective 4: stopping AI fabrication → your Tailoring & Export engine), handing off cleanly to **Isheeka** (`Slide 4`), then leading Editor/Diff/PDF live demos in Q&A.
- **If presented individually:** Deliver **all 10 slides end-to-end (~6–7 minutes)** using the script below, making **Slide 7 (`Guardrailed bullet rewriting`)** and **Slide 8 (`Implementation & my role`)** your technical centerpiece.

---

## 3. Slide-by-Slide Individual Presentation Script (10 Slides)

- **Slide 1 — Cover (`20s`):** *"Respected faculty, examiners, and our industry mentor Mr. Mahendra Dutta — I am Adhiraj Das (`BWU/BTD/23/009`), presenting **Noetrix**, our explainable resume screening and tailoring platform built during our industrial internship at Ardent Computech Pvt. Ltd."*
- **Slide 2 — Index (`10s`):** *"I will cover our internship context, both user portals, system architecture, the six-metric scoring math, our safety and zero-fabrication guardrails, empirical results with my tailoring and export implementation, and references."*
- **Slide 3 — Internship & Project Context (`35s`):** *"Traditional ATS tools frustrate candidates with zero actionable feedback, while sending a resume directly to unconstrained generative AI often causes dangerous fabrications—inventing fake metrics or unlearned skills. Our engineering objective was to pair deterministic scoring with factual, validated AI rewriting."*
- **Slide 4 — Candidate & Recruiter Experience (`45s`):** *"Candidates upload a resume, inspect 'What the ATS Sees', review scores, and launch the interactive AI Editor to upgrade weak bullets with word-level accept/reject diffs and live re-scoring. Recruiters share that exact scoring engine across up to 50 CVs with dossier inspection and CSV export."*
- **Slide 5 — System Architecture & Process Flow (`45s`):** *"Look at the bottom branch of our architecture: candidate bullet tailoring NEVER hits an LLM directly. Every request flows through PII Redaction -> Bounded GenAI -> our Zero-Fabrication Validation Engine -> verified bullet or rule-based fallback, completely decoupled from deterministic numeric scoring."*
- **Slide 6 — Explainable Scoring & Soft Knockout (`40s`):** *"Six deterministic dimensions—Keyword Match (`30%`), Semantic Fit (`20%`), Experience (`20%`), prestige-free Education (`10%`), Impact (`10%`), and Format Hygiene (`10%`)—compute `S_raw`, guarded by the `50%` contextual Must-Have Knockout Gate so tailoring never rewards empty keyword stuffing."*
- **Slide 7 — Trust, Safety & Privacy Guardrails (`50s`):** *"While applied bullets outweigh ungrounded keyword lists and recruiters get deterministic tie-breaking, the center card highlights the safety pipeline I worked on: PII stripping -> bounded Groq generation -> strict deterministic checks rejecting fabricated metrics, skills, or meaning reversals -> human-in-the-loop accept/reject."*
- **Slide 8 — Results & Conclusion + YOUR ROLE (`60s` — SPOTLIGHT):** *"Across `2,000` repeatability evaluations, the system achieved `0.000` variance, `42.4 ms` core speed, and `0.892 s` per 20-CV batch (`0/20` post-validation hallucinations in `eval_genai.py`). In **my specific role — Tailoring & Export**, I engineered the `improver.py` tailoring service, 21 passive-to-active Google XYZ fallback rules, the four-stage `validate_bullet_rewrite()` Zero-Fabrication Validator, grounded synonym suggestions (`GROUNDED_MAPPINGS`), the interactive React word-level `DiffPreviewModal` with live `/api/score` delta recalculation, four ATS-safe single-column ReportLab PDF resume templates validated in round-trip parser tests, and wrapped `jsPDF` report export."*
- **Slide 9 — References (`10s`):** *"Grounded in Sentence-BERT (`2019`), scikit-learn (`2011`), `all-MiniLM-L6-v2`, Next.js, FastAPI, Groq, Mermaid, and ReportLab."*
- **Slide 10 — Thank You (`10s`):** *"Thank you. I can demonstrate live bullet tailoring, diff review, and ATS-safe PDF export whenever you are ready."*

---

## 4. "Use of AI" Justification for Tailoring & Export (Vital for `PROJ-CSD781`)

Examiners ask: *"Why use GenAI at all if you built 21 regex rules—and if you use GenAI, how do you stop ChatGPT-style fake resume metrics?"* Use this crisp answer:

1. **Why GenAI is Genuinely Useful for Bullet Tailoring:**
   - Regex rules (`"Worked on building X"` -> `"Built X"`) cleanly fix common passive prefixes offline, **but rules alone cannot restructure cluttered grammar across diverse roles into crisp Google XYZ phrasing (`Accomplished [X], measured by [Y], by doing [Z]`)** while preserving technical nuance.
2. **Why Unbounded GenAI Fails Hiring Ethics (and How We Constrain It):**
   - Naive LLM prompting invents numbers (`"improved latency by 45%"`), injects missing JD buzzwords (`"Kubernetes"`), or reverses sentence polarity (`"Prevented bugs"` -> `"Engineered bugs"`).
   - So **GenAI acts solely as a constrained prose proposer**, checked immediately by `validate_bullet_rewrite()`:
     - Any added number (`rewrite_nums - orig_nums`), dropped number (`orig_nums - rewrite_nums`), or changed number-word (`"four"` -> `"five"`) -> **Rejected**.
     - Any unconfirmed skill from `ALL_TAXONOMY_SKILLS` not in original bullet / confirmed skills -> **Rejected**.
     - Any heading/degree line (`is_non_bullet_line()`) or meaning-reversal verb swap -> **Rejected**.
   - Even better: if Groq fails validation OR `LLM_MODE=off`, execution falls back seamlessly to deterministic `WEAK_OPENER_REPLACEMENTS` rules (`0/20` hallucinations in `eval_genai.py`!), and the user still approves every word-level diff individually!

---

## 5. Slide-vs-Code Consistency Cheat Sheet

- **Slide 5 & 7 (`Groq LLaMA 3.3 70B`):** Live backend `render.yaml` / `/api/llm/health` configures Groq **`openai/gpt-oss-20b`** (`LLM_MODE` toggleable between live Groq and 21 deterministic XYZ rules).
- **Slide 7 (`Skills 0.8x / General 0.5x`):** Actual `keyword_scorer.py` implements **`1.0x` work · `0.8x` projects · `0.5x` skills · `0.3x` raw text**.
- **Slide 3 (`400+ skills`) & Slide 8 (`42 tests`):** Current repo uses **136 canonical taxonomy skills** + **42 synonyms** + TF-IDF extraction, and passes **`86 / 86` `pytest` tests** across 13 files (plus `eval_genai.py` `0/20` hallucinations).

---

## 6. Modules You Own & Key Technical Facts

- **Tailoring & Guardrails ([improver.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/services/improver.py)):**
  - `validate_bullet_rewrite()`: checks `is_non_bullet_line()`, `extract_numbers()` (normalizing commas so `15,000 == 15000`), `extract_number_words()` (ignoring idioms like `"one of"`), unconfirmed skills, and `MEANING_REVERSAL_PAIRS`.
  - `enhance_single_bullet()` & `tailor_resume_to_jd()`: `WEAK_OPENER_REPLACEMENTS` (21 passive openers), `is_action_verb_word()` (strict verb/lemma check across `64` `ACTION_VERBS` so `"Did"` isn't stemmed to `"Directed"`), `GROUNDED_MAPPINGS` with `word_boundary_match()` (so `"Robert"` never triggers `"bert"` -> `transformers`), and genuine score delta (`after_score - original_score`) recalculated by `score_resume_against_jd()`.
- **Backend PDF & CSV Export ([pdf_generator.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/services/pdf_generator.py), [export.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/routers/export.py)):**
  - `generate_resume_pdf()`: 4 single-column ReportLab templates (`classic`, `modern`, `compact`, `executive`), XML-escaped, zero tables/columns. Verified round-trip in `tests/test_templates.py`: re-parses via `pdf_parser.py` with `detected_columns == 1`, all 3 core sections found, `parse_confidence >= 0.85`, 100% bullets preserved.
  - Sanitization: `Content-Disposition` filename regex (`[^a-zA-Z0-9_\-]`) stops CRLF/quote header injection; `/api/export-csv` calls `sanitize_csv_cell()` (`'` prefix before `=`, `+`, `-`, `@`).
- **Frontend Editor, Diff Modal & Audit Report ([editor/page.tsx](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/frontend/app/candidate/editor/page.tsx), [DiffPreviewModal.tsx](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/frontend/components/candidate/DiffPreviewModal.tsx), [export-pdf.ts](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/frontend/lib/export-pdf.ts)):**
  - `structuredClone` state updates passed directly into `handleRescore(updated)` (fixing stale React closure bug), word-level diff UI (`renderWordLevelDiff`), and A4 paginated `jsPDF` score report (`splitTextToSize()` wrapping).

---

## 7. Tough Examiner Viva Q&A

**Q1: If a bullet has zero numbers, why doesn't Noetrix suggest a placeholder like `"X%"`?**  
> *Templates with unverified placeholders often get accidentally exported verbatim onto real job applications. `validate_bullet_rewrite()` blocks any new numeric fabrication and instead returns a rationale telling the candidate specifically what metric to supply (e.g., latency reduction, dataset scale, or user count).*

**Q2: How did you verify `"15,000"` vs `"15000"` or `"Robert"` vs `"BERT"` wouldn't break your validator?**  
> *`extract_numbers()` strips thousands commas inside digits (`(?<=\d),(?=\d)`) before set subtraction so valid number reformatting is accepted. `GROUNDED_MAPPINGS` and skill validation use `word_boundary_match()` instead of substring `in`, verified in `tests/test_improver_validator.py`.*

**Q3: How do you prove your exported PDF won't fail real-world ATS scanners?**  
> *`tests/test_templates.py` runs an automated round-trip integrity check across all 4 ReportLab templates (`classic`, `modern`, `compact`, `executive`), feeding generated PDF bytes back through our own `parse_pdf_bytes()` parser and asserting `detected_columns == 1`, zero tables, `parse_confidence >= 0.85`, and 100% bullet preservation.*

**Q4: Why build a word-level Diff Preview Modal instead of auto-rewriting the resume?**  
> *AI suggestions must stay advisory so candidates retain full authorship and truthfulness. Seeing color-coded word additions/deletions with per-item checkboxes guarantees human-in-the-loop accountability.*

---

## 8. Live Demo Plan (`2 Minutes`)

1. On `/candidate/report`, click **Download PDF Report** (`jsPDF` audit summary) -> click **Open AI Resume Editor**.
2. Type or locate `"Worked on building REST APIs with FastAPI."` -> click sparkle **Enhance** (`"Built REST APIs with FastAPI."` + honest metric nudge) -> click **Tailor Experience** -> inspect `DiffPreviewModal` -> click **Apply Selected** -> show live score recalculation and download an ATS-safe ReportLab PDF.
