# Viva & Presentation Study Guide — Samprikta De
**Role:** Scoring and Ranking  
**Roll No.:** `23010333055` | **Student Code:** `BWU/BTD/23/056`  
**Course:** Industry Internship on Generative AI and Large Language Models (`PROJ-CSD781`) — B.Tech CSE (Data Science)  
**Institution & Host:** Brainware University (Dept. of CSE — Cyber Security & Data Science) · Ardent Computech Pvt. Ltd. (`17 Jul – 26 Oct 2026`, Mentor: **Mr. Mahendra Dutta**)  
**Live Deployment:** Frontend `https://noetrix-virid.vercel.app/` · Backend `https://noetrix-api.onrender.com/docs` · Repo `https://github.com/dhrubojyotihazra/Noetrix`

---

## 1. Your Exact PPT Edits (10-Slide Internship Deck)

Before presenting, edit **only two places** in the shared 10-slide presentation template:

- **Slide 1 (Cover):** Change the presenter line to:  
  `Samprikta De • BWU/BTD/23/056 • Roll No. 23010333055`
- **Slide 8 (`Implementation & my role` box):** Replace the box text with:  
  > **My documented role:** Deterministic Scoring Engine & Batch Ranker.  
  > **Stack:** Python · `scikit-learn` (TF-IDF + char n-grams) · Sentence-Transformers (`all-MiniLM-L6-v2`) · NLTK POS Filtering · 6-Tier Tie-Break Ranker.  
  > **Deployment:** Vercel frontend + Render API (`/api/score`, `/api/rank`, `/how-scoring-works`).

---

## 2. Format Strategy: Group vs Individual Presentation

- **If presented together (Official Group Flow — One Turn Each, Whole Slides Only):** After Isheeka finishes `Slide 4`, you hold **Turn 3 (`Slide 5` whole slide — Explainable Scoring & Soft Knockout)**, presenting all 6 weighted formulas, cosine clamp, and $50\%$ gate cleanly before handing off to **Tiyasha** (`Slide 6`).
- **If presented individually:** Deliver **all 10 slides end-to-end (~6–7 minutes)** using the script below, pausing extra long on **Slide 6 (Math & Gate)**, **Slide 7 (Evidence Weights & Tie-Break Key)**, and **Slide 8 (`Implementation & my role`)**.

---

## 3. Slide-by-Slide Individual Presentation Script (10 Slides)

- **Slide 1 — Cover (`20s`):** *"Respected faculty and mentor Mr. Mahendra Dutta — I am Samprikta De (`BWU/BTD/23/056`), presenting **Noetrix**, our explainable resume screening and tailoring platform developed during our industrial internship on Generative AI & LLMs at Ardent Computech Pvt. Ltd."*
- **Slide 2 — Index (`10s`):** *"Today I will walk through the internship context, Candidate and Recruiter portals, system architecture, the exact mathematical scoring engine, trust and privacy guardrails, our benchmark results and my engineering role, and references."*
- **Slide 3 — Internship & Project Context (`35s`):** *"Commercial ATS products operate as black boxes—keyword stuffing fools naive filters while unconstrained LLM evaluators drift across runs and carry institutional bias. Our objective was to build an auditable scoring core with zero score jitter, contextual evidence checks, prestige-free education, and privacy-safe AI refinement."*
- **Slide 4 — Candidate & Recruiter Experience (`40s`):** *"Both user doors share the exact same scoring engine—ensuring what a candidate improves matches what a recruiter ranks on. Candidates review evidence behind every point; recruiters customize weights, batch screen up to 50 CVs, inspect dossiers, and export CSV shortlists."*
- **Slide 5 — System Architecture & Process Flow (`45s`):** *"Our Next.js frontend and stateless FastAPI backend strictly separate deterministic analytics from GenAI. Scoring combines placement rules and Sentence-BERT/TF-IDF semantics with zero LLM involvement in numbers, while optional GenAI only enters behind PII redaction and deterministic checks."*
- **Slide 6 — Explainable Scoring & Soft Knockout (`55s` — CORE SLIDE):** *"As shown in the equations, recruiters can adjust weights and we auto-normalize `w_i` to sum to `1`. Across our six signals—Keyword Match (`30%`), Semantic Fit (`20%`), Experience (`20%`), prestige-free Education (`10%`), Impact (`10%`), and Format Hygiene (`10%`)—we compute `S_raw`. Notice `S_sem`: raw cosine similarity in `[0.15, 0.65]` maps linearly to `[0, 100]`. Then the 50% Must-Have Gate checks contextual coverage `CR`: if `< 0.50` of mandatory skills are proven outside a bare skills list, `S_final = min(S_raw, 50)` in the Weak band."*
- **Slide 7 — Trust, Safety & Privacy Guardrails (`50s`):** *"To defeat keyword stuffing, applied experience bullets earn `1.0x` credit (and `0.8x` for project evidence in code), whereas an unbacked skills list only earns `0.5x`. Every candidate tie resolves reproducibly through our 6-tier `SortKey` tuple (`final score -> CR -> keyword -> experience -> impact -> FIFO index`), while recruiter resumes stay ephemeral in memory."*
- **Slide 8 — Results & Conclusion + YOUR ROLE (`60s` — SPOTLIGHT):** *"Benchmarks over `2,000` evaluations showed `0.000` variance, `42.4 ms` per resume, and `0.892 s` for 20 resumes—capping keyword-stuffed CVs at `50` while legacy ATS scored them `94.2%`. In **my specific role — Scoring & Ranking**, I implemented all six modular scorers in `app/services/scorer/`, clause-segmented TF-IDF + POS noun filtering (`tfidf.py`), symmetric skill synonym mapping (`synonyms.py`), overlapping job interval merging (`experience_scorer.py`), calibrated low-RAM TF-IDF + topic cosine fallback for Render (`embeddings.py`), and the 6-tier `ranker.py` leaderboard + formula-safe CSV exporter."*
- **Slide 9 — References (`10s`):** *"Built on Sentence-BERT (`2019`), scikit-learn (`2011`), `all-MiniLM-L6-v2`, Next.js, FastAPI, Groq, Mermaid, and ReportLab."*
- **Slide 10 — Thank You (`10s`):** *"Thank you. Happy to walk through the live `/how-scoring-works` rubric, recruiter leaderboard, or answer questions."*

---

## 4. "Use of AI" Justification for Scoring & Ranking (Vital for `PROJ-CSD781`)

Examiners WILL ask: *"This is a GenAI & LLMs course—why didn't you let an LLM compute the candidate scores?"* Deliver this four-part scientific justification:

1. **Zero-Jitter Repeatability (`0.000` vs `±8.4` Points):** Zero-shot LLM scoring suffers stochastic variance across identical runs. Regulatory standards (NYC Local Law 144 bias audits, EU AI Act High-Risk AI) require reproducible, explainable scoring criteria.
2. **Neural NLP Embeddings ARE AI—Just the Right Kind (`all-MiniLM-L6-v2`):**
   - Instead of using a slow generative decoder to guess scores, Semantic Fit (`20%`) uses a **pretrained Transformer encoder (`Sentence-BERT` / `all-MiniLM-L6-v2`, 384-d embeddings)** to measure paraphrased contextual alignment (`"built REST microservices"` <-> `"engineered distributed backend APIs"`).
   - Where exact hard skills matter (`FastAPI`, `PostgreSQL`, `PyTorch`), embeddings blur similar tokens together—so we pair neural cosine similarity with **deterministic taxonomy + clause-level TF-IDF + 42 canonical synonyms**.
3. **Resilient Cloud Fallback (`embeddings.py`):** When cloud containers hit Render's 512 MB RAM ceiling (`RENDER=true` or `SEMANTIC_MODE=tfidf`), PyTorch would OOM-crash. Our calibrated fallback combines CV-filler-filtered unigram TF-IDF + baseline-subtracted char (3–5) n-grams + coarse domain-topic cosine (`cos_uni * 0.95 + cos_char * 0.45 + (cos_topic ** 0.5) * 0.42 + 0.05`)—preserving `75.6%` strong match vs `44.4%` keyword stuffer vs `43.2%` non-technical sales CV without touching 500 MB RAM!
4. **Speed & Scale:** Evaluating 20 resumes takes `0.892 s` on CPU rather than `~96 s` of serialized LLM judge prompts.

---

## 5. Slide-vs-Code Trap Sheet (MUST KNOW Slide 7!)

| Slide Item | Subtle Difference in Live Codebase | Winning Viva Answer |
| :--- | :--- | :--- |
| **Slide 7 (`Skills 0.8x / General 0.5x`)** | [keyword_scorer.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/services/scorer/keyword_scorer.py) actually scores **`1.0x` work bullets · `0.8x` project bullets/tech · `0.5x` skills list · `0.3x` general text** | *"Slide 7 shows our earlier 3-tier slide summary; in final calibration we inserted a dedicated `0.8x` tier for verified project portfolios and tightened bare skills lists to `0.5x` (`0.3x` general text) so keyword stuffing loses even more ground."* |
| **Slide 3 (`400+ skills`)** | `skills_taxonomy.json` has **136** canonical skills + **42** synonyms (`synonyms.py`) + open TF-IDF noun extraction | *"Our curated dictionary has 136 canonical technical skills + 42 synonyms, dynamically extended on unseen JDs via clause-level TF-IDF."* |
| **Slide 8 (`42 tests`)** | Updated `pytest` suite now passes **`86 / 86` tests** across 13 files (`tests/test_scoring_integrity.py`, `test_ranker.py`, `test_bugfixes.py`) | *"42 was the initial internship count; final regression and integrity hardening brought us to 86 passing tests."* |

---

## 6. Modules You Own & Exact Formulas

- **6 Metrics (`noetrix/backend/app/services/scorer/`):**
  1. `keyword_scorer.py` (`30%`): `1.0x / 0.8x / 0.5x / 0.3x`, expands `"X or Y"` groups, checks `42` synonyms + `"rest apis" -> "rest api"`.
  2. `semantic_scorer.py` (`20%`): `clamp((sim - 0.15) / 0.50, 0, 1) * 100` over `summary + work + projects` (max 400 words).
  3. `experience_scorer.py` (`20%`): `60%` merged month intervals (`estimate_years_of_experience()` avoids double-counting parallel internships and never scans bullets for dates) + `40%` active openers (`30 + ratio * 70` across `64` `ACTION_VERBS`).
  4. `education_scorer.py` (`10%`): `PhD 100`, `Master/M.Tech/M.Sc/MCA 90`, `Bachelor/B.Tech/B.Sc/B.E/BCA 80`, `Associate 60`, `Diploma 50`, base `40`; `+5` per cert (max `+15`), `+5` if meets JD requirement. Zero university prestige bias.
  5. `impact_scorer.py` (`10%`): 10 quantification regexes; `30 + min(1.0, quant_ratio / 0.40) * 70` (`>= 40%` metric bullets -> `100`).
  6. `format_scorer.py` (`10%`): Starts at `100`, deducts `-15` per missing core section (`experience`/`education`/`skills`), `-10` email, `-5` phone, `-15` multi-column, `-10` tables, `-20` `<150` words / `-10` `>1500` words (floor `10`).
- **NLP Filtering (`tfidf.py` & `synonyms.py`):** Splits JD on bullet/clause boundaries without pre-stripping stopwords (`stop_words=None`), runs `_matched_multiword_subfragments()` so `"scikit-learn"` / `"hugging face"` / `"rest api"` don't leak fragments like `"scikit"`, `"face"`, `"api"`, and keeps non-cyclic synonyms (removed false positive `"cv": "computer vision"`).
- **Ranker (`ranker.py`):** `(-overall_score, -must_have_coverage, -keyword_match.score, -experience.score, -impact.score, idx)` + RFC 4180 CSV with `sanitize_csv_cell()` (`'` prefix before `=`, `+`, `-`, `@`).

---

## 7. Tough Examiner Viva Q&A

**Q1: How do you stop a "keyword stuffer" who pastes all JD buzzwords in their Skills section?**  
> *Three layers: (1) Skills-only matches get penalized `0.5x` weight (`0.3x` raw text) instead of `1.0x`. (2) Semantic Fit ignores the `skills` list entirely—only comparing work/project narrative against JD duties. (3) The 50% Soft Knockout Gate requires contextual proof outside `skills`; failing `<50%` caps total score at `50.0` (`Weak`). On `scripts/run_regression.py`, `cv_04_keyword_stuffer` scores `47.8%` MiniLM (`44.4%` Render fallback), always `Weak`.*

**Q2: Why map cosine similarity `[0.15, 0.65]` to `[0, 100]` instead of multiplying by 100?**  
> *Unrelated English texts still share MiniLM cosine ~`0.10–0.15`, while genuine domain fits saturate ~`0.65`. Without rescaling, an unrelated Sales CV looks like "15%" and an ideal ML Engineer only gets "65%". Linear clamping stretches the informative band evenly onto the `[0, 100]` scale.*

**Q3: How do you compute experience if a candidate held two overlapping internships?**  
> *`experience_scorer.py` converts every job date range into integer month intervals `(start_m, end_m)`, sorts them, and merges overlapping ranges—so concurrent Jan–Jun + Mar–Aug roles count as `8` unique months, never `12`. It also avoids scanning `w.bullets` for years.*

**Q4: Why combine TF-IDF + taxonomy matching WITH MiniLM embeddings instead of using just one?**  
> *Exact matching handles hard requirements (`PyTorch` vs `TensorFlow`) that dense embeddings blur together, while embeddings capture paraphrased duties TF-IDF misses. Together they cover both precision and recall—and TF-IDF+topic cosine doubles as our zero-OOM cloud fallback.*

---

## 8. Live Demo Plan (`2 Minutes`)

1. Open `/how-scoring-works` -> trace the 6 default weights, placement weights (`1.0 / 0.8 / 0.5 / 0.3`), Soft Knockout threshold (`< 50%`), and prestige-free rule.
2. Open `/recruiter/setup` -> click **Auto-Extract Skills** -> tweak weight sliders (auto-normalized sum) -> load demo CVs on `/recruiter/upload` -> inspect ranks, Must-Have Coverage %, and Candidate Dossier Drawer on `/recruiter/results`.
