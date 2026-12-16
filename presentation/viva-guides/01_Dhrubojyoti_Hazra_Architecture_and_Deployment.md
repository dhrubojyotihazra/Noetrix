# Viva & Presentation Study Guide — Dhrubojyoti Hazra
**Role:** Architecture and Deployment (Team Lead)  
**Roll No.:** `23010333015` | **Student Code:** `BWU/BTD/23/015`  
**Course:** Industry Internship on Generative AI and Large Language Models (`PROJ-CSD781`) — B.Tech CSE (Data Science)  
**Institution & Host:** Brainware University (Dept. of CSE — Cyber Security & Data Science) · Ardent Computech Pvt. Ltd. (`17 Jul – 26 Oct 2026`, Mentor: **Mr. Mahendra Dutta**)  
**Live Deployment:** Frontend `https://noetrix-virid.vercel.app/` · Backend `https://noetrix-api.onrender.com/docs` · Repo `https://github.com/dhrubojyotihazra/Noetrix`

---

## 1. Your Exact PPT Edits (10-Slide Internship Deck)

Because you created the 10-slide template on your details, your slides already match **Slide 1** (`Dhrubojyoti Hazra • BWU/BTD/23/015 • Roll No. 23010333015`) and **Slide 8** (`Implementation & my role`). Make sure your Slide 8 box matches the verified live deployment stack:

> **My documented role:** Architecture & Deployment (Team Lead).  
> **Stack:** Next.js 15 · React 19 · TypeScript · FastAPI · Pydantic · MiniLM / TF-IDF Fallback · Groq (`openai/gpt-oss-20b`).  
> **Deployment:** Vercel stateless frontend + Render Docker API + 7-tool stdio MCP Server.

---

## 2. Format Strategy: Group vs Individual Presentation

- **If presented together (Official Group Flow):** You hold **Turn 3 (`Slide 5` — System Architecture & Deployment)** AND return for **Turn 6 Lead Wrap (`Slides 8, 9, 10` — Empirical Results, Team Contributions, References & Live Demo)**, plus handle Vercel/Render/MCP/512 MB architectural Q&A.
- **If presented individually:** Deliver **all 10 slides end-to-end (~6–7 minutes)** cleanly using the script below, pausing extra long (`45–60s`) on **Slide 5 (System Architecture)** and **Slide 8 (`Implementation & my role`)**.

---

## 3. Slide-by-Slide Individual Presentation Script (10 Slides)

- **Slide 1 — Cover (`20s`):** *"Respected faculty, examiners, and our industry mentor Mr. Mahendra Dutta — I am Dhrubojyoti Hazra (`BWU/BTD/23/015`), and I present **Noetrix**: an explainable resume screening and tailoring platform with guardrailed generative AI, built during our industrial internship at Ardent Computech Pvt. Ltd."*
- **Slide 2 — Index (`10s`):** *"I will cover the internship context, both user portals, our decoupled architecture, the six-metric scoring math, our trust and privacy guardrails, empirical results alongside my architecture and deployment contributions, and live project links."*
- **Slide 3 — Internship & Project Context (`35s`):** *"Conventional ATS systems fail in four ways: candidates get black-box rejections, keyword stuffers bypass naive filters, university prestige introduces bias, and raw LLMs hallucinate resume achievements. Our five engineering objectives address every one of these with deterministic, evidence-backed scoring and ephemeral PII-safe GenAI."*
- **Slide 4 — Candidate & Recruiter Experience (`40s`):** *"Both user doors share one deterministic scoring core. Candidates upload PDF/DOCX/TXT resumes, inspect 'What the ATS Sees', review six dimension scores and top fixes, and interactively tailor weak bullets. Recruiters configure weights and requirements, screen up to 50 resumes together, inspect candidate dossiers, and export clean CSVs."*
- **Slide 5 — System Architecture & Process Flow (`50s`):** *"Architectural separation is our key reliability decision. Next.js on Vercel handles presentation and browser-tab state (`sessionStorage`), calling our stateless FastAPI REST layer on Render. Scoring runs inside a deterministic engine with local embeddings (and a low-RAM fallback in cloud free-tier containers). Crucially, Generative AI sits off to the side on a strict redacted path: PII redaction -> bounded Groq JSON -> Zero-Fabrication Validator -> user review."*
- **Slide 6 — Explainable Scoring & Soft Knockout (`45s`):** *"Six normalized metrics sum to `S_raw`: Keyword Match (`30%`), Semantic Fit (`20%` mapped linearly from `[0.15, 0.65]` cosine), Experience (`20%`), prestige-free Education (`10%`), Quantified Impact (`10%`), and Format Hygiene (`10%`). Then our 50% Must-Have Coverage Gate checks contextual proof outside the skills list—if below `50%`, `S_final` is capped at `50.0` in the Weak band."*
- **Slide 7 — Trust, Safety & Privacy Guardrails (`45s`):** *"Three guarantees protect trust: placement-weighted skill evidence beats bare keyword dumps, four-step guardrailed rewriting prevents fake metrics/skills, and six-tier deterministic tie-breaking makes recruiter shortlists reproducible—all without saving resumes to any backend database."*
- **Slide 8 — Results & Conclusion + YOUR ROLE (`60s` — SPOTLIGHT):** *"Empirically, across `40 × 50 = 2,000` repeatability evaluations, Noetrix achieved `0.000` variance, `42.4 ms` per resume, and `0.892 s` per 20-CV batch. Now focusing on **my own role — Architecture & Deployment**: I designed the three-tier stateless separation, wired all 6 FastAPI routers (`health`, `parse`, `score`, `rank`, `improve`, `export`), enforced CORS and upload guardrails (`5 MB`, extension/legacy `.doc` checks), built the 7-tool stdio MCP server sharing the exact same scoring and ranking engine, isolated Render's 512 MB RAM OOM issue with automatic low-RAM fallback, and shipped continuous deployments on Vercel and Render."*
- **Slide 9 — References (`10s`):** *"Grounded in Sentence-BERT (`Reimers & Gurevych, 2019`), scikit-learn (`Pedregosa et al., 2011`), `all-MiniLM-L6-v2`, Next.js, FastAPI, Groq, Mermaid, and ReportLab."*
- **Slide 10 — Thank You (`10s`):** *"Thank you. Our live demo, Swagger docs, and GitHub repository are ready for questions or a live walkthrough."*

---

## 4. "Use of AI" Architectural Justification (Vital for `PROJ-CSD781`)

Examiners in a **Generative AI & LLMs** course want proof that AI is *architecturally necessary* and *scientifically bounded*, not slapped on randomly. Use this exact framing:

1. **Why Hybrid Architecture (Deterministic Core + Bounded GenAI)?**
   - **Never use an LLM for numeric scoring:** Unconstrained LLM scoring has high run-to-run jitter (`±8.4` points in benchmark comparisons), violates fairness auditability (e.g., NYC Local Law 144 / EU AI Act principles), cannot reliably rank 50 resumes under latency/rate limits, and cannot explain exact sub-point math.
   - **Use GenAI selectively in 4 scoped modules via `app/genai/llm.py`:** (1) `cv_extract.py` hybrid parse recovery when rules confidence `< 0.6`, (2) `jd_extract.py` nuance extraction of JD skills, (3) `explain.py` natural-language summary of verified score evidence, and (4) `improver.py` transforming passive bullets into active Google XYZ statements.
2. **Why Architect a Centralized Gateway (`app/genai/llm.py`)?**
   - Isolating Groq behind `complete_json()` lets `LLM_MODE` toggle globally between `"on"` (live Groq `openai/gpt-oss-20b`, `temperature=0`, `Semaphore(3)` concurrency cap, SHA-256 256-entry 1h cache, `20s` timeout, JSON-repair/429 backoff) and `"off"` (zero-downtime deterministic rules fallback across all 4 call sites).
3. **Why Include Both Neural Embeddings (`all-MiniLM-L6-v2`) AND Low-RAM Fallback (`embeddings.py`)?**
   - Dense sentence embeddings (`all-MiniLM-L6-v2`, 384-d) capture semantic paraphrases without generative hallucination. However, PyTorch + MiniLM allocates `>512 MB` RAM and triggers Linux `SIGKILL` (`HTTP 502`) on Render Free Tier. Engineering `_is_memory_constrained()` (`SEMANTIC_MODE=tfidf`, `RENDER=true`, or cgroup `< 1.2 GB`) lets Render stay rock-solid `<50 ms` using calibrated TF-IDF + char n-gram + domain-topic cosine while preserving the exact canonical regression bands (`75.6%` strong match).

---

## 5. Slide-vs-Code Consistency Trap Sheet (Must Know Before Viva!)

If an examiner compares the 10-slide PPT against the live GitHub codebase, explain these updated engineering improvements calmly:

| Topic | Written on 10-Slide PPT | Exact Verified Live Codebase Fact | How to Answer Smoothly |
| :--- | :--- | :--- | :--- |
| **Skill Vocabulary** | Slide 3: `400+ technical skills` | [skills_taxonomy.json](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/nlp/skills_taxonomy.json) has **136 canonical taxonomy skills** (8 categories) + **42 synonym mappings** (`synonyms.py`) + open TF-IDF noun extraction | *"Our curated core dictionary holds 136 canonical skills plus 42 synonyms, and TF-IDF generalizes dynamically beyond fixed lists to unseen JD terminology."* |
| **Frontend Stack** | Slide 5: `Next.js 14 / React 18` | `noetrix/frontend/package.json` runs **Next.js `15.1.12` + React `19.0.0`** | *"Our initial internship design targeted Next 14/React 18; in final deployment we upgraded to Next.js 15.1 and React 19."* |
| **Groq Model** | Slides 5, 7, 8: `Groq · LLaMA 3.3 70B` | Live `render.yaml` & `llm.py` default to **`openai/gpt-oss-20b`** (configurable via `LLM_MODEL`; Render live demo currently runs `LLM_MODE=off` unless key/mode are set in dashboard) | *"Model selection is externalized in `LLM_MODEL`—we tested LLaMA-class models and configured `openai/gpt-oss-20b` in `render.yaml`, with `LLM_MODE` switchable cleanly between live Groq and offline rules."* |
| **GenAI Scope** | Slide 5 arrow only shows bullet rewrite | Actual code guards **4 GenAI endpoints** (`cv_extract`, `jd_extract`, `explain`, `improver`) | *"Slide 5 simplifies the candidate tailoring path; the same redacted `complete_json` gateway also powers optional hybrid CV/JD parsing and grounded explanations."* |
| **Placement Weights** | Slide 7: `Skills 0.8x / General 0.5x` | Actual [keyword_scorer.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/services/scorer/keyword_scorer.py): **`1.0x` work · `0.8x` projects · `0.5x` skills · `0.3x` raw text** | *"In final calibration we added an explicit `0.8x` project-evidence tier for students/builders and tightened unbacked skills lists down to `0.5x` (`0.3x` raw) to stop stuffing harder."* |
| **Automated Tests** | Slide 8: `42 automated tests passed` | Current repo passes **`86 / 86` `pytest` tests** across 13 files + `eval_genai.py` (`92.5%` P / `87.8%` R / `90.1%` F1, `0/20` hallucinations) | *"42 was our initial internship suite; post-internship hardening and regression coverage expanded the verified suite to 86 passing tests."* |

---

## 6. Modules You Own & Key Technical Facts

- **FastAPI Entry & Middleware ([main.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/main.py)):** Dynamic CORS via `ALLOWED_ORIGINS` + regex `https://.*\.vercel\.app` (never wildcard `"*"` in production).
- **All 6 Routers (`noetrix/backend/app/routers/`):** `health.py` (`/api/health`, `/api/llm/health`), `parse.py` (`/api/parse` with `MAX_UPLOAD_SIZE_MB=5.0`, legacy `.doc` -> `400`, oversize -> `413`, `run_in_threadpool`; `/api/parse-jd`), `score.py` (`/api/score`, `/api/explain`), `rank.py` (`/api/rank`), `improver.py` (`/api/improve/bullet`, `/api/improve/tailor`), `export.py` (`/api/export-csv`, `/api/export-pdf`).
- **Frontend API & Privacy ([api.ts](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/frontend/lib/api.ts), [next.config.ts](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/frontend/next.config.ts)):** Strips trailing slashes on `NEXT_PUBLIC_API_URL`, proxies `/api/*` locally, keeps state solely in browser `sessionStorage` (`tests/test_storage_claims.py` asserts zero `localStorage`).
- **MCP Server ([app/mcp_server.py](file:///c:/Users/HP/Desktop/dhruv/Noetrix/noetrix/backend/app/mcp_server.py)):** 7 stdio tools (`score_resume`, `score_resume_file`, `parse_resume`, `parse_resume_file`, `parse_job_description`, `rank_resumes`, `explain_score`), logs strictly to `stderr` so `stdout` stays pure JSON-RPC.

---

## 7. Tough Examiner Viva Q&A

**Q1: Why choose a stateless REST + `sessionStorage` architecture instead of PostgreSQL/MongoDB?**  
> *Resumes hold sensitive PII. Keeping scoring and parsing 100% stateless in request memory eliminates server-side data breach liability, GDPR retention complexity, and cross-session contamination while letting users export portable PDFs or CSVs before closing the tab.*

**Q2: How did you solve deployment failures on Render Free Tier's 512 MB memory limit?**  
> *Live testing exposed Linux OOM `SIGKILL` (`HTTP 502`) when `sentence-transformers` imported PyTorch inside Render's 512 MB container. I added automatic constrained-memory detection (`RENDER=true`, `SEMANTIC_MODE=tfidf`, cgroup `< 1.2 GB`) in `embeddings.py` so cloud deployments switch to our calibrated zero-OOM TF-IDF + char n-gram + topic fallback in `< 50 ms`, while local environments still load MiniLM.*

**Q3: Why build an MCP server alongside REST endpoints?**  
> *Exposing `score_resume` and `rank_resumes` over Model Context Protocol lets AI IDE agents and Claude/Cursor invoke the exact deterministic scoring and 6-tier ranking code directly over `stdio` JSON-RPC—turning Noetrix into a deterministic grounding tool for agentic workflows too.*

**Q4: How does batch upload of 50 resumes avoid timing out your backend?**  
> *`recruiter/upload` caps at `MAX_RESUMES = 50` and calls `/api/parse` sequentially per file in `run_in_threadpool`, isolating individual corrupt files into `failedUploads`. Then `/api/rank` scores all parsed JSON payloads in a single sub-second request.*

**Q5: How do you separate dev/test tooling from production container builds?**  
> *`requirements.txt` contains strictly runtime dependencies used inside Render's Docker image, while test runners like `pytest` live separately in `requirements-dev.txt`.*

---

## 8. Live Demo Plan (`2 Minutes`)

1. Open `https://noetrix-api.onrender.com/api/health` and `/docs` to show live API status and Pydantic Swagger contracts.
2. Open `https://noetrix-virid.vercel.app/` -> show Candidate & Recruiter doors -> open DevTools `Application` (`localStorage` empty, `sessionStorage` active only per tab) -> click **Clear my data**.
