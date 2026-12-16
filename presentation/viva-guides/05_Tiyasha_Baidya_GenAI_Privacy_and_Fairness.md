# Viva & Presentation Study Guide — Tiyasha Baidya
**Role:** GenAI, Privacy and Fairness  
**Roll No.:** `23010333025` | **Student Code:** `BWU/BTD/23/025`  
**Course:** Industry Internship on Generative AI and Large Language Models (`PROJ-CSD781`) — B.Tech CSE (Data Science)  
**Institution & Host:** Brainware University (Dept. of CSE — Cyber Security & Data Science) · Ardent Computech Pvt. Ltd. (`17 Jul – 26 Oct 2026`, Mentor: **Mr. Mahendra Dutta**)  
**Live Deployment:** Frontend `https://noetrix-virid.vercel.app/` · Backend `https://noetrix-api.onrender.com/docs` · Repo `https://github.com/dhrubojyotihazra/Noetrix`

---

## 1. Your Exact PPT Edits (10-Slide Internship Deck)

Before presenting, edit **only two places** in the shared 10-slide presentation template:

- **Slide 1 (Cover):** Change the presenter line to:  
  `Tiyasha Baidya • BWU/BTD/23/025 • Roll No. 23010333025`
- **Slide 8 (`Implementation & my role` box):** Replace the box text with:  
  > **My documented role:** GenAI Gateway, Privacy Redaction & Algorithmic Fairness.  
  > **Stack:** Python · Groq SDK (`openai/gpt-oss-20b`, `temp=0`) · Strict JSON Schema · Regex PII Redactor · SHA-256 Cache · Offline Rules Fallback.  
  > **Deployment:** Vercel frontend + Render API (`/api/llm/health`, `/api/explain`, `redact.py`, `llm.py`).

---

## 2. Format Strategy: Group vs Individual Presentation

- **If presented together (Official Group Flow — One Turn Each, Whole Slides Only):** After Samprikta finishes Scoring (`Slide 5`), you hold **Turn 4 (`Slide 6` whole slide — Trust, Safety & Privacy Guardrails)**, presenting Evidence placement weights (`1.0 / 0.8 / 0.5 / 0.3`), 6-tier tie-breaker, 4-step Guardrailed Rewriting, and Privacy/Fairness by Design before handing off cleanly to **Dhrubojyoti** (`Slides 7–10`).
- **If presented individually:** Deliver **all 10 slides end-to-end (~6–7 minutes)** using the script below, making **Slide 5 (Bounded GenAI pathway)**, **Slide 7 (Trust, Safety & Privacy Guardrails)**, and **Slide 8 (`Implementation & my role`)** your strongest analytical showcase.

---

## 3. Slide-by-Slide Individual Presentation Script (10 Slides)

- **Slide 1 — Cover (`20s`):** *"Respected faculty, examiners, and mentor Mr. Mahendra Dutta — I am Tiyasha Baidya (`BWU/BTD/23/025`), presenting **Noetrix**: an explainable resume screening and tailoring system with guardrailed generative AI developed during our industrial internship at Ardent Computech Pvt. Ltd."*
- **Slide 2 — Index (`10s`):** *"I will walk through our internship motivation, dual user portals, decoupled system architecture, deterministic scoring rubric, trust, privacy and GenAI guardrails, empirical results alongside my module implementation, and references."*
- **Slide 3 — Internship & Project Context (`35s`):** *"Hiring tools fail trust on two fronts: legacy systems discriminate silently via school prestige or keyword stuffing, while naive generative AI violates privacy and hallucinates achievements. Our engineering objectives combine prestige-free deterministic scoring with ephemeral memory handling and strictly redacted GenAI."*
- **Slide 4 — Candidate & Recruiter Experience (`40s`):** *"Candidates inspect what the parser reads, receive a grounded explanation of strengths and gaps, and retain per-change control over suggestions. Recruiters see identical evidence metrics across batches without black-box rejections."*
- **Slide 5 — System Architecture & Process Flow (`45s`):** *"Our key architectural safeguard is gating every Generative AI call behind **PII Redaction -> Bounded Groq Inference (`temp=0`, strict JSON schema) -> Post-Validation & Offline Rules Fallback**, while numeric scoring executes separately in deterministic code so no LLM prompt can inject bias or score noise."*
- **Slide 6 — Explainable Scoring & Soft Knockout (`40s`):** *"Notice Fairness right inside the 6-metric design: Education (`10%`) evaluates degree level and certifications with zero university-prestige weighting, and Mandatory Skills (`CR < 0.50` gate) apply uniformly across candidates—producing deterministic bands (`Strong / Moderate / Weak`) with human oversight."*
- **Slide 7 — Trust, Safety & Privacy Guardrails (`55s` — CORE SLIDE):** *"Here are our three trust guarantees: (1) applied work/project proof outweighs bare skills lists, (2) our four-step GenAI pipeline strips names, emails, phones, URLs, and demographic fields BEFORE calling Groq and validates outputs strictly before display, and (3) zero resumes are persisted server-side while recruiters resolve ties cleanly with the human decision always final."*
- **Slide 8 — Results & Conclusion + YOUR ROLE (`60s` — SPOTLIGHT):** *"Empirical evaluation across `2,000` runs verified `0.000` variance, `42.4 ms` per resume, and `0.892 s` per 20-resume batch—while `eval_genai.py` achieved `92.5%` precision / `90.1%` F1 and `0/20` post-validation hallucinations. In **my specific role — GenAI, Privacy & Fairness**, I built the central Groq gateway (`app/genai/llm.py`) with `temperature=0`, `Semaphore(3)` concurrency throttling, `256`-entry SHA-256 `1h` caching, bounded JSON-repair/429 retries, and graceful `LLM_MODE` offline fallback; implemented `redact.py` stripping PII & demographic attributes while keeping job years (`2021-2023`) intact; added grounded post-validation in `explain.py`, `jd_extract.py`, and `cv_extract.py`; and removed college-prestige bias from evaluation."*
- **Slide 9 — References (`10s`):** *"Built on Sentence-BERT (`2019`), scikit-learn (`2011`), `all-MiniLM-L6-v2`, Next.js, FastAPI, Groq, Mermaid, and ReportLab."*
- **Slide 10 — Thank You (`10s`):** *"Thank you. I can inspect `/api/llm/health`, explain our PII redactor and validation benchmarks, and answer questions."*

---

## 4. "Use of AI" Ethical & Technical Justification (`PROJ-CSD781` Centerpiece!)

This is **your home turf** when examiners probe how Generative AI is justified in an LLM capstone:

1. **Why GenAI is Bounded (`4` Task-Specific Entrypoints, `0` Scoring Authority):**
   - High-stakes hiring requires determinism and bias compliance (EU AI Act High-Risk AI & NYC Local Law 144). Using zero-shot LLMs as a holistic scorer causes `±8.4` point jitter, leaks unredacted applicant PII to external inference providers, and offers weak auditability.
   - Instead, we constrain Groq (`temperature=0`, strict `additionalProperties: false` JSON schema) to **four bounded language/extraction roles**:
     1. **Hybrid CV Rescue (`cv_extract.py`):** Only when deterministic rules score `< 0.6` confidence, verified line-by-line via `rapidfuzz`.
     2. **JD Criteria Parsing (`jd_extract.py`):** Extracts nuanced requirement vs preference phrases, post-filtered so unsupported hallucinations are dropped (`92.5%` precision / `87.8%` recall / `90.1%` F1).
     3. **Score Explanation (`explain.py`):** Translates verified score metrics into readable strengths/gaps/fixes—passing **only score numbers & keyword lists (zero raw CV text)** and verifying every claim cites an actual matched/missing skill or metric before accepting `"llm"` output.
     4. **XYZ Bullet Rewriting (`improver.py`):** Improves fluency of weak bullets, strictly audited by `validate_bullet_rewrite()`.
2. **Privacy First Before Every External API Call (`redact.py`):**
   - Drops lines with demographic signals (`DOB`, `gender`, `sex`, `marital status`, `nationality`, `religion`, `citizenship`, `passport`).
   - Masks email -> `[EMAIL]`, URL -> `[LINK]`, candidate name tokens -> `[NAME]`, and phone numbers -> `[PHONE]` using `_is_plausible_phone()` so employment year spans like `2021-2023` remain completely intact!
3. **Engineering Reliability Without Single-Point AI Failure:**
   - If `LLM_MODE=off`, key is missing, Groq times out (`20s` default), or HTTP `429` persists past `2.0s` backoff, `LLMUnavailable` triggers clean **zero-crash deterministic fallbacks** across all 4 modules—keeping `/api/llm/health` honest (`reachable: false` without exposing secrets) and never leaking CV/JD payloads in logs.

---

## 5. Slide-vs-Code Consistency Cheat Sheet

- **Slides 5, 7, 8 (`Groq LLaMA 3.3 70B`):** Live `render.yaml` & `llm.py` (`GET /api/llm/health`) configure **`openai/gpt-oss-20b`** (`LLM_MODEL` configurable via env; Render defaults `LLM_MODE=off` so live demos run deterministically offline unless enabled in Render Dashboard secrets).
- **Slide 5 (GenAI arrow only on bullet rewriting):** Know that the same `redact.py` -> `llm.py` -> validator pattern guards **4 GenAI paths** (`cv_extract`, `jd_extract`, `explain`, `improver`).
- **Slide 7 (`Skills 0.8x / General 0.5x`) & Slide 8 (`42 tests`):** Implemented `keyword_scorer.py` uses **`1.0x / 0.8x projects / 0.5x skills / 0.3x raw text`**, and the test suite now passes **`86 / 86` `pytest` tests** (`tests/test_adapter.py`, `test_jd_extract.py`, `test_cv_extract.py`, etc.).

---

## 6. Modules You Own & Key Technical Facts

- **`noetrix/backend/app/genai/llm.py`:** `complete_json()`, `check_llm_health()`, `_prepare_strict_schema()`, `threading.Semaphore(3)`, in-memory `SHA256(model : PROMPT_VERSION : system : user)` cache capped at **256 entries / 3600s TTL**, 1 schema/JSON repair retry + 1 `429` retry (`2.0s`), `{"type": "json_object"}` fallback, zero sensitive logging.
- **`noetrix/backend/app/genai/redact.py`:** `redact_pii()`, `_is_plausible_phone()` (`>= 9` digits, leading `+`, or bracketed area code), `SENSITIVE_LINE_KEYWORDS`, newline-preserving cleanup.
- **`noetrix/backend/app/genai/explain.py`:** Never sends raw resume text to Groq; verifies every strength mentions a matched skill or metric and every gap mentions a missing skill or low metric, falling back to `_build_rules_explanation()`.
- **Fairness Rules:** Prestige-free education scoring ([education_scorer.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/services/scorer/education_scorer.py) ignores IIT/Ivy/Tier-1 college names) + human-in-the-loop shortlist statuses (`no auto-reject`).

---

## 7. Tough Examiner Viva Q&A

**Q1: Doesn't your phone-number regex break employment year ranges like `"2021-2023"` or `"2019 - 2024"`?**  
> *Good catch—naive digit regexes corrupt dates! In `redact.py`, `_is_plausible_phone()` validates every candidate match: a bare 8-digit sequence like `20212023` is rejected unless it carries at least 9 digits, a leading `+` country code, or area-code parentheses—preserving career timelines while still redacting US/Indian phone formats (tested in `tests/test_adapter.py`).*

**Q2: What proof do you have that the LLM doesn't fabricate score explanations?**  
> *First, `explain()` never even receives raw resume text—only the numeric rubric outputs and matched/missing skill lists. Second, a post-validation check verifies every returned strength references an actual matched skill or dimension, and every gap references a real missing skill or low score; otherwise it discards Groq output and serves `_build_rules_explanation()` (`generated_by="rules"`).*

**Q3: How do you control latency, duplicate cost, and Groq API rate limits?**  
> *In `llm.py`, `threading.Semaphore(3)` caps concurrency, deterministic SHA-256 caching deduplicates identical requests across a 256-entry 1-hour LRU-like store, `LLM_TIMEOUT` defaults to `20.0s`, and HTTP `429` errors trigger a bounded `2.0s` sleep and single retry before gracefully falling back to local rules.*

**Q4: How do you test these guardrails quantitatively?**  
> *`tests/test_adapter.py`, `tests/test_jd_extract.py`, `tests/test_cv_extract.py`, and `scripts/eval_genai.py` verify PII stripping, cache TTL/size bounds, 429/JSON retry behavior, `92.5%` JD precision / `90.1%` F1 across 6 JDs, and `0 / 20` post-validation bullet hallucinations (`0.0%`).*

---

## 8. Live Demo Plan (`2 Minutes`)

1. Open `https://noetrix-api.onrender.com/api/llm/health` -> show structured health JSON (`mode`, `provider`, `model: "openai/gpt-oss-20b"`, `reachable`, zero API key leakage).
2. On `/candidate/analyze` & `/candidate/report`, show the stateless privacy guarantee (`sessionStorage` only, zero DB), the grounded **Auditable ATS Score Explanation** card (`Generated by: RULES` or `LLM`), and `Extraction Source` provenance badge.
