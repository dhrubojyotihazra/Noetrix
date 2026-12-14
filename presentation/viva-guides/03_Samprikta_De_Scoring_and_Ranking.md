# Viva Preparation Guide — Samprikta De
**Role:** Scoring and Ranking  
**Roll No:** `23010333055` | **Student Code:** `BWU/BTD/23/056`  
**Course / Capstone:** Generative AI & LLMs — Brainware University & Ardent Computech Pvt. Ltd. (Mentor: Mr. Mahendra Dutta)

---

## 1. Your 30-Second Opening Pitch
> *"I am Samprikta De, and I built the **Deterministic 6-Metric Scoring Engine and Batch Ranker** for Noetrix. In our system, an LLM never assigns or modifies a candidate's score—because pure LLM scoring varies randomly across runs. Instead, I engineered six transparent, reproducible mathematical and NLP dimensions—combining placement-weighted keyword matching, MiniLM dense semantic embeddings, merged-interval career tenure, prestige-free education, impact metrics, and format health—guarded by a 50-point Must-Have Soft Knockout cap and a 6-tier deterministic tie-breaker."*

---

## 2. Files & Modules You Own (Know Exact Names)
- **Scoring Core (`noetrix/backend/app/services/scorer/`):**
  - `engine.py`: `score_resume_against_jd()` (orchestrator, weight normalizer, Soft Knockout cap, match bands, priority fixes, `ats_sees`)
  - `keyword_scorer.py`: `score_keywords()` (placement-weighted hard skills + synonym lookup)
  - `semantic_scorer.py`: `score_semantic_fit()` (dense cosine linear mapping)
  - `experience_scorer.py`: `estimate_years_of_experience()`, `score_experience()`
  - `education_scorer.py`: `score_education()`, `DEGREE_HIERARCHY`
  - `impact_scorer.py`: `score_impact()`
  - `format_scorer.py`: `score_format_health()`
- **ML / NLP Scoring Utilities (`noetrix/backend/app/nlp/`):**
  - `embeddings.py`: `get_embedding_model()`, `compute_semantic_similarity()` (`all-MiniLM-L6-v2` + TF-IDF fallback)
  - `tfidf.py`: `extract_jd_keywords()`, `compute_keyword_overlap()`, `GENERIC_NON_SKILLS`
  - `synonyms.py`: `SYNONYM_MAP`, `normalize_term()`, `get_synonyms()`
  - `tokenizer.py`: `ACTION_VERBS` (63 verbs), `QUANTIFICATION_PATTERNS` (10 regexes), `count_quantified_bullets()`, `count_action_verbs()`
- **Recruiter Batch Ranker:** `noetrix/backend/app/services/ranker.py`: `rank_resumes_batch()`, `generate_candidates_csv()`, `sanitize_csv_cell()`
- **Tests & Benchmarks:** `tests/test_scoring_integrity.py`, `tests/test_ranker.py`, `tests/test_jd_extract.py`, `tests/test_bugfixes.py`, `scripts/run_regression.py`

---

## 3. Exact Formulas & Numbers (Must Know Cold for Viva)

### Overall Composite Score
1. Recruiter weights auto-normalize: `norm_w[k] = w[k] / sum(w)`.
2. Default weights: **Keyword Match `30%` + Semantic Fit `20%` + Experience `20%` + Education `10%` + Impact `10%` + Format `10%` = `100%`**.
3. `raw_composite = round(sum(metric.score * norm_w[k]), 1)`.

### The 6 Metrics
1. **Keyword Match (`30%`, `keyword_scorer.py`):**
   - Collects unique JD terms from `must_have_skills + nice_to_have_skills + keywords` (splitting `"X or Y"` groups).
   - **Placement Weighting** per skill (with synonym expansion):
     - Found in **work experience bullets** → `1.0x` credit
     - Found in **project bullets / tech stack** → `0.8x` credit
     - Found in **standalone skills section** → `0.5x` credit (penalizes unbacked keyword dumps!)
     - Found only in **general raw text** → `0.3x` credit
   - Score = `min(100.0, round((accumulated_score / len(unique_jd_skills)) * 100.0, 1))`.
2. **Semantic Fit (`20%`, `semantic_scorer.py` + `embeddings.py`):**
   - Encodes JD text vs candidate narrative (`summary + work titles/bullets + projects`, max 400 words each) using **`sentence-transformers/all-MiniLM-L6-v2`** (384-dimensional embeddings on CPU) when adequate RAM is available.
   - Linearly maps realistic cosine range `[0.15, 0.65]` to `[0%, 100%]`:
     `score = clamp((cos - 0.15) / 0.50, 0, 1) * 100`
   - **Constrained-RAM / Render Free-Tier Mode (`SEMANTIC_MODE=tfidf` or `RENDER=true`):** Combines CV-filler-filtered unigram TF-IDF cosine + baseline-subtracted `char_wb` (3–5) n-gram cosine + coarse domain-topic histogram cosine (`min(0.95, max(0.10, cos_uni * 0.95 + cos_char * 0.45 + (cos_topic ** 0.5) * 0.42 + 0.05))`), calibrated directly against MiniLM's output scale so regression bands (`strong`/`moderate`/`weak`) hold without exceeding Render's 512 MB RAM ceiling.
3. **Experience (`20%`, `experience_scorer.py`):**
   - **`60%` Tenure:** Extracts date spans (`YYYY - YYYY/Present`) from work entries, **merges overlapping month intervals** so parallel internships don't double-count, and divides `est_years / req_years` (capped at `100.0`; `100.0` if `req_years <= 0`).
   - **`40%` Action Verbs:** Checks first 3 words of each work bullet against 63 `ACTION_VERBS`. `verb_score = min(100.0, 30.0 + (action_verb_count / total_bullets) * 70.0)`.
4. **Education (`10%`, `education_scorer.py`):**
   - Degree tiers: `PhD/Doctor = 100`, `Master/MBA/MS/M.Tech/M.Sc/MCA = 90`, `Bachelor/BS/B.Sc/BA/B.Tech/B.E/BCA = 80`, `Associate = 60`, `Diploma = 50`, base = `40`.
   - `+5` per certification (max `+15`), `+5` if meeting/exceeding `jd.education_required`. Zero university prestige weight.
5. **Impact (`10%`, `impact_scorer.py`):**
   - Scans work bullets against 10 regexes (`%`, `$`, `3x`, user/request counts, verb+number, time savings, `#1/top N`, `over N`, `from X to Y`, `100,000`).
   - `score = 30.0 + min(1.0, (quant_ratio / 0.40)) * 70.0` → **`>= 40%` quantified bullets earns 100/100**.
6. **Format Health (`10%`, `format_scorer.py`):**
   - Starts at `100.0`; deducts `-15` per missing essential section (`experience`, `education`, `skills`), `-10` missing email, `-5` missing phone, `-15` multi-column, `-10` tables, `-20` `<150` words or `-10` `>1500` words (floor `10.0`).

### Soft Knockout Cap, Bands & 6-Tier Tie-Breaker
- **50% Soft Knockout Cap (`engine.py`):** For every `must_have_skill`, requires **both** a match AND contextual evidence *outside* the standalone `skills` list (summary, work bullets, project bullets/tech, or edu bullets). If `coverage_ratio < 0.50` and `raw_composite > 50.0` (with cap enabled), score is capped at **`50.0`** and `match_band` is forced to **`"weak"`**.
- **Match Bands:** `strong >= 75.0`, `moderate >= 50.0`, `weak < 50.0` (or capped).
- **6-Tier Tie-Breaking (`ranker.py`):**
  1. `overall_score` (desc)
  2. `must_have_coverage` (desc)
  3. `keyword_match.score` (desc)
  4. `experience.score` (desc)
  5. `impact.score` (desc)
  6. Original upload index `idx` (FIFO asc)

---

## 4. Tough Examiner Viva Q&A

**Q1: Why clamp semantic cosine similarity with `(cos - 0.15) / 0.50` instead of just multiplying cosine by 100?**  
> *Raw MiniLM cosine similarity between two real documents rarely spans 0 to 1: unrelated texts often still score ~0.10–0.15, while strong real resume-JD matches typically fall around 0.60–0.70. Without calibration, a great candidate looks like "65%" while an unrelated sales CV looks like "20%". Linearly mapping `[0.15, 0.65]` to `[0%, 100%]` calibrates Semantic Fit onto the same 0–100 scale as the other five metrics.*

**Q2: How do you stop a candidate who dumps all JD keywords at the bottom of their CV ("keyword stuffer")?**  
> *Three defenses work together: (1) Keywords only in the skills list earn `0.5x` credit (and raw text `0.3x`), not `1.0x`. (2) The 50% Soft Knockout checks for contextual proof **outside** the skills list (`outside_skills_text`); if they lack `<50%` contextual must-haves, they are hard-capped at `50.0` in the `weak` band. (3) In `scripts/run_regression.py`, `cv_04_keyword_stuffer` scores `47.8%` (`weak`) under MiniLM (`44.4%` in Render mode), and a keyword-stuffed sales CV is held `<= 50.0` (`weak`).*

**Q3: Why a "Soft Knockout" cap at 50 instead of hard-rejecting with 0?**  
> *A hard 0 hides borderline candidates who may simply use alternative terminology or have transferable skills. Capping at 50 (`weak` band) keeps qualified candidates at the top while keeping capped profiles visible in the recruiter leaderboard for human oversight.*

**Q4: Why does Noetrix use both TF-IDF and Sentence-Transformers instead of just one?**  
> *They solve complementary problems. TF-IDF + taxonomy word-boundary matching catches exact hard skills (`FastAPI`, `PostgreSQL`, `Docker`) that dense embeddings blur together, while MiniLM captures semantic paraphrases (`"built REST microservices"` vs `"engineered distributed backend APIs"`). Also, TF-IDF acts as our zero-RAM deterministic fallback if MiniLM exceeds Render's 512 MB limit.*

**Q5: What bugs did we fix in Scoring & NLP during final review?**  
> *1) Fixed `tfidf.py` so TF-IDF runs per line/clause without pre-stripping stopwords and blocks split sub-fragments of multi-part taxonomy skills (`_matched_multiword_subfragments`)—eliminating cross-bullet junk keywords like `"proven building"`, `"postgresql proven"`, `"scikit"`, and `"face"`, raising rules JD precision to 92.5%. 2) Fixed `synonyms.py` cyclic maps (`aws`/`nlp`), mapped `"rest apis" -> "rest api"`, and removed `"cv" -> "computer vision"`. 3) Merged overlapping job date intervals in `experience_scorer.py` and stopped scanning bullets for years. 4) Added `0.8x` project-evidence weighting in `keyword_scorer.py` and `B.Tech/M.Tech` support in `education_scorer.py`.*

---

## 5. Individual Live Demo Checklist (2 Minutes)
1. Open `/how-scoring-works` and briefly highlight the 6 weights + Soft Knockout + Fairness Charter.
2. Open `/recruiter/setup` → adjust sliders (e.g., boost Keyword Match) → proceed to `/recruiter/upload` → click **Load 5 Demo Candidate Resumes** → **Score & Rank 5 Candidates**.
3. On `/recruiter/results`, point out how **Alice Walker** ranks #1 (`Strong`), while **Bob Miller** & **Carol Danvers** are capped at `50.0%` (`Weak`) due to missing contextual must-haves, then open a Dossier Drawer and export CSV.
