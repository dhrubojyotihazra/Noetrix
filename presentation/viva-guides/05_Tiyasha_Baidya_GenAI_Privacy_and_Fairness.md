# Viva Preparation Guide — Tiyasha Baidya
**Role:** GenAI, Privacy and Fairness  
**Roll No:** `23010333025` | **Student Code:** `BWU/BTD/23/025`  
**Course / Capstone:** Generative AI & LLMs — Brainware University & Ardent Computech Pvt. Ltd. (Mentor: Mr. Mahendra Dutta)

---

## 1. Your 30-Second Opening Pitch
> *"I am Tiyasha Baidya, and I owned **Generative AI, Privacy, and Fairness** in Noetrix. My responsibility was making sure AI helps candidates without introducing randomness, bias, hallucinations, or privacy leaks. I built the centralized Groq LLM adapter with strict JSON schemas, SHA-256 caching, and concurrency limits; the regex PII redactor that strips names, emails, phones, and demographic attributes before any API call; grounded score explanations; and prestige-free fairness rules across the scoring pipeline."*

---

## 2. Files & Modules You Own (Know Exact Names)
- **GenAI Guardrail Package (`noetrix/backend/app/genai/`):**
  - `llm.py`: `complete_json()`, `check_llm_health()`, `get_llm_config()`, `_prepare_strict_schema()`, `_SEMAPHORE = threading.Semaphore(3)`, `_CACHE` (SHA-256, max 256 entries, 3600s TTL), `LLMUnavailable`
  - `redact.py`: `redact_pii()`, `_is_plausible_phone()`, `SENSITIVE_LINE_KEYWORDS`
  - `jd_extract.py`: `extract_jd_criteria()`, `_validate_and_filter_skills()`
  - `cv_extract.py`: `extract_cv_structure_hybrid()`, `_fuzzy_matches_source()`, `_date_in_source()`
  - `explain.py`: `explain()`, `_build_rules_explanation()`, `Explanation`
- **Fairness Rules in Scorers:**
  - `noetrix/backend/app/services/scorer/education_scorer.py` (institutional prestige-free scoring)
  - `noetrix/backend/app/services/scorer/engine.py` (human-in-the-loop advisory band, deterministic non-discrimination)
- **Tests & Eval:** `tests/test_adapter.py`, `tests/test_jd_extract.py`, `tests/test_cv_extract.py`, `tests/test_scoring_integrity.py` (`test_explain_endpoint_returns_grounded_explanation`), `scripts/eval_genai.py`

---

## 3. Exact Guardrails & Numbers (Know Every Guarantee)

### A. Central Groq LLM Adapter (`app/genai/llm.py`)
- **Strict Determinism & Schema Control:**
  - Calls Groq with **`temperature=0`** and configurable timeout (`LLM_TIMEOUT`, default `20.0s`).
  - Recursively injects `"additionalProperties": False` via `_prepare_strict_schema()` to use `response_format={"type": "json_schema", ..., "strict": True}`, with automatic fallback to `{"type": "json_object"}` if rejected by a model.
- **Resilience & Cost Control:**
  - **Concurrency Limiter:** `threading.Semaphore(3)` caps simultaneous Groq calls at 3.
  - **In-Memory SHA-256 Cache:** Keys on `SHA256(model : PROMPT_VERSION : system : user)`, capped at **256 entries** with **1-hour (3600s) TTL eviction**.
  - **Bounded Retries:** Retries once with a repair prompt on `JSONDecodeError` / Pydantic `ValidationError`, and backs off `2.0s` once on HTTP `429 RateLimitError`.
  - **Graceful Degradation:** Raises `LLMUnavailable` if `LLM_MODE != "on"` or API key missing/failing—every caller (`jd_extract`, `cv_extract`, `explain`, `improver`) falls back seamlessly to deterministic rules.
  - **Zero Sensitive Logging:** Logs only model name, latency, and character lengths—never CV text, JD text, or API keys.

### B. PII Redaction Before Any LLM Call (`app/genai/redact.py`)
Non-negotiable invariant: unredacted CVs are **never** transmitted to Groq.
1. Drops entire lines matching `SENSITIVE_LINE_KEYWORDS` (`date of birth`, `dob:`, `gender:`, `sex:`, `marital status`, `nationality:`, `religion:`, `citizenship:`, `passport`).
2. Replaces emails → `[EMAIL]` and URLs/LinkedIn/GitHub → `[LINK]`.
3. Replaces phone numbers → `[PHONE]`, guarded by `_is_plausible_phone()` (requires `>= 9` digits, leading `+`, or bracketed area code) so employment year ranges like **`2021-2023`** are preserved intact!
4. Replaces candidate name tokens (`len > 2`) → `[NAME]` and collapses duplicate tags on a line without swallowing `\n` linebreaks.

### C. Post-Generation Validation (`jd_extract.py`, `cv_extract.py`, `explain.py`)
- **`jd_extract.py`:** `_validate_and_filter_skills()` drops generic words (`GENERIC_NON_SKILLS`) and verifies every LLM-extracted skill (or a known synonym) actually exists in the raw JD text before normalizing to canonical form.
- **`cv_extract.py`:** Only triggered when rules parsing is weak (`parse_confidence < 0.6`, missing core section, or `bullets > 3x` markers). Verifies LLM companies/institutions (`rapidfuzz >= 75`), bullets (`>= 90`), years (`_date_in_source`), and skills (`word_boundary_match` against raw text).
- **`explain.py`:** Passes **only structured score facts** (never raw PII) to Groq. Post-checks that every generated strength mentions a matched skill or metric name, and every gap mentions a missing skill or low metric; otherwise falls back to `_build_rules_explanation()` (`generated_by="rules"`).

### D. Algorithmic Fairness & Bias Mitigation
- **No Institutional Prestige Bias (`education_scorer.py`):** Evaluates degree tier (`PhD`, `Master/M.Tech`, `Bachelor/B.Tech`, etc.) and certifications, strictly ignoring whether the candidate went to an Ivy League/IIT or a local state university.
- **Demographic Stripping (`redact.py`):** Removes gender, DOB, nationality, marital status, religion before AI processing.
- **Human-in-the-Loop Advisory Posture:** No candidate is auto-rejected on the backend; recruiters manually assign `shortlisted`, `hold`, or `rejected` statuses, and every rank is fully auditable.

---

## 4. Tough Examiner Viva Q&A

**Q1: Why is `LLM_MODE` configurable (`on`/`off`), and why not use an LLM for scoring directly?**  
> *Hiring tools face fairness and auditability requirements (e.g., EU AI Act High-Risk principles and NYC Local Law 144 bias audits). Unconstrained LLM scoring suffers from stochastic variance—giving the same candidate different scores across runs. By isolating scoring to deterministic math/embeddings and keeping the LLM strictly for bounded extraction, explanation, and rephrasing—with `LLM_MODE=off` as a 100% functional baseline—Noetrix guarantees 0.0 score jitter and zero downtime if Groq rate-limits or goes offline.*

**Q2: How do you prove the LLM doesn't leak PII or hallucinate explanations?**  
> *First, `redact_pii()` scrubs names, emails, phones, URLs, and protected demographic lines before constructing the prompt, while preserving work years like `2021-2023` (verified by `tests/test_adapter.py`). Second, `explain()` never sends the raw resume at all—only the numeric score summary and matched/missing skill lists—and validates that every output sentence cites a real matched/missing keyword or metric before accepting `generated_by="llm"`.*

**Q3: What happens if a user uploads a CV and Groq hits HTTP 429 rate limits or returns malformed JSON?**  
> *`complete_json()` detects `RateLimitError`, sleeps 2 seconds, and retries once. On `JSONDecodeError` or Pydantic `ValidationError`, it appends the validation error to the conversation and sends a repair retry prompt. If it still fails, it raises `LLMUnavailable` and the endpoint seamlessly returns the deterministic rules output (`generated_by="rules"` / `extraction_method="rules"`), so the user never sees a 500 crash.*

**Q4: How does your fairness design compare to commercial AI hiring controversies (like Amazon's famous biased recruiting tool)?**  
> *Historical ML hiring models trained on past hiring decisions learned proxy biases from school names, gender markers, and zip codes. Noetrix avoids training opaque classifiers on historical hiring labels altogether: it strips demographic lines, ignores university prestige (`education_scorer.py`), weights applied project/work skills identically regardless of pedigree, and shows recruiters exact evidence snippets.*

**Q5: What quantitative proof do you have for your GenAI guardrails?**  
> *In `noetrix/backend/scripts/eval_genai.py` across 6 labelled JDs and 20 adversarial/edge-case bullets, deterministic rules + post-validation achieve **92.5% precision, 87.8% recall, 90.1% F1** on JD extraction, and **0.0% post-validation hallucinations (0/20)**—catching invented numbers, dropped metrics, changed number-words, unconfirmed skills, and meaning flips in `tests/test_improver_validator.py` and `tests/test_adapter.py`.*

---

## 5. Individual Live Demo Checklist (2 Minutes)
1. Check `https://noetrix-api.onrender.com/api/llm/health` to show live Groq configuration (`mode`, `provider`, `model`, `reachable`, with zero API key leaked).
2. On `/candidate/analyze`, point out the privacy notice (*"No server-side storage"*, and when `LLM_MODE=on`, *"AI features send your CV text with name, email and phone removed to Groq"*).
3. On `/candidate/report`, highlight the **Auditable ATS Score Explanation** card (`Generated by: RULES` or `LLM`) showing grounded strengths, gaps, and fixes, plus the **Extraction Source** badge in "What the ATS Sees".
