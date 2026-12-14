# Viva Preparation Guide — Dhrubojyoti Hazra
**Role:** Architecture and Deployment (Team Lead)  
**Roll No:** `23010333015` | **Student Code:** `BWU/BTD/23/015`  
**Course / Capstone:** Generative AI & LLMs — Brainware University & Ardent Computech Pvt. Ltd. (Mentor: Mr. Mahendra Dutta)  
**Live Links:** Frontend `https://noetrix-virid.vercel.app/` · Backend `https://noetrix-api.onrender.com/` (`https://noetrix-api.onrender.com/docs`) · Repo `https://github.com/dhrubojyotihazra/Noetrix`

---

## 1. Your 30-Second Opening Pitch
> *"I am Dhrubojyoti Hazra, and I owned **System Architecture and Deployment** for Noetrix. My job was designing the decoupled three-tier stateless architecture—connecting our Next.js 15 frontend on Vercel to our containerized FastAPI backend on Render—wiring all six API routers with strict Pydantic contracts, enforcing upload/CORS/size guardrails, exposing the scoring engine as a 7-tool MCP server, and keeping candidate data completely ephemeral with zero server-side database storage."*

---

## 2. Files & Modules You Own (Know Exact Names)
- **FastAPI Entrypoint & CORS:** `noetrix/backend/app/main.py`
- **API Routers (`noetrix/backend/app/routers/`):**
  - `health.py`: `GET /api/health`, `GET /api/llm/health`
  - `parse.py`: `POST /api/parse` (multipart upload), `POST /api/parse-jd`
  - `score.py`: `POST /api/score`, `POST /api/explain`
  - `rank.py`: `POST /api/rank`
  - `improver.py`: `POST /api/improve/bullet`, `POST /api/improve/tailor`
  - `export.py`: `POST /api/export-csv`, `POST /api/export-pdf`
- **Pydantic Contracts (`noetrix/backend/app/schemas/`):** `resume.py` (`ParsedResume`), `jd.py` (`JDFeatures`), `scoring.py` (`ScoreResult`, `ScoringConfig`, `RankedCandidate`), `improver.py` (`TailorResumeResponse`, `DiffItem`)
- **MCP Integration:** `noetrix/backend/app/mcp_server.py`, `noetrix/backend/mcp_server.py`, `noetrix/backend/README_MCP.md`
- **Frontend API Client & Proxy:** `noetrix/frontend/lib/api.ts`, `noetrix/frontend/next.config.ts` (rewrites `/api/:path*` to `NEXT_PUBLIC_API_URL`), `noetrix/frontend/components/ui/Navbar.tsx` & `Footer.tsx` (`Clear my data`)
- **Deployment & Security Tests:** `vercel.json`, `render.yaml`, `noetrix/backend/Dockerfile`, `noetrix/backend/requirements.txt` vs `requirements-dev.txt`, `tests/test_main_cors.py`, `tests/test_parse_endpoint.py`, `tests/test_storage_claims.py`, `tests/test_mcp_server.py`

---

## 3. Core Architectural Decisions & Hard Numbers (Verify Before Speaking)
1. **Stateless Three-Tier Flow:**
   - Upload → `POST /api/parse` returns `ParsedResume` JSON → stored only in browser `sessionStorage` (`noetrix_resume`, `noetrix_jd`, `noetrix_score`, `noetrix_ranked_results`) → deleted automatically when tab closes or on **Clear my data**. Verified by `tests/test_storage_claims.py` (never uses `localStorage`).
2. **Threadpool Offloading for Async Responsiveness:**
   - In `routers/parse.py`, CPU-bound `pdfplumber`/`python-docx` parsing and hybrid extraction run inside `await run_in_threadpool(...)` so FastAPI's async event loop doesn't block concurrent health/API requests.
3. **Upload & Security Guardrails:**
   - Rejects missing filenames (`400`), rejects legacy `.doc` with actionable guidance (`400`), allows only `.pdf`, `.docx`, `.txt` (`400` otherwise), enforces `MAX_UPLOAD_SIZE_MB` (default `5.0 MB` → `413 Payload Too Large`).
   - CORS in `app/main.py` does **not** use wildcard `"*"`; reads `ALLOWED_ORIGINS` (`http://localhost:3000,https://noetrix.vercel.app`) and `ALLOWED_ORIGIN_REGEX` (`https://.*\.vercel\.app`) so preview deployments also work safely.
4. **Render 512 MB Free-Tier Memory Mitigation (Live Fix):**
   - `sentence-transformers` (`all-MiniLM-L6-v2`) + PyTorch allocates >512 MB RAM on Render Free Tier, causing Linux `SIGKILL` OOM (HTTP `502` on `/api/score` and `/api/rank`) before Python `try/except` can catch it.
   - Fix (`app/nlp/embeddings.py` + `render.yaml`): Added `SEMANTIC_MODE` (`auto` / `minilm` / `tfidf`) and automatic constrained-memory detection (`RENDER=true` or Linux cgroup limit `< 1.2 GB`). On Render Free Tier, it skips importing PyTorch/MiniLM entirely and uses our calibrated unigram TF-IDF + baseline-subtracted 3–5 char-ngram + coarse domain-topic cosine scorer (`cos_uni * 0.95 + cos_char * 0.45 + (cos_topic ** 0.5) * 0.42 + 0.05`), keeping RAM low and latency sub-50 ms while running full MiniLM locally (`SEMANTIC_MODE=auto`/`minilm`).
   - Also set `USE_TF=0` / `TRANSFORMERS_NO_TF=1` to avoid loading TensorFlow when PyTorch is used.
5. **MCP (Model Context Protocol) Server:**
   - `FastMCP("noetrix-ats")` over `stdio` exposes 7 tools (`score_resume`, `score_resume_file`, `parse_resume`, `parse_resume_file`, `parse_job_description`, `rank_resumes`, `explain_score`) with all logs redirected to `stderr` so `stdout` stays pure JSON-RPC.
6. **Verified Benchmarks & Test Suite:**
   - Full `pytest` suite: **85 passing tests** across 13 test files (`tests/test_bugfixes.py` included).
   - GenAI eval (`eval_genai.py`, `LLM_MODE=off`): **92.5%** Mean Precision, **87.8%** Mean Recall, **90.1%** Mean F1 across 6 JDs, **0.0%** post-validation hallucinations across 20 bullets.
   - **Important note vs older printed slides:** Older slides mention `LLaMA 3.3 70B` and `71/71` tests; in the live deployed config (`render.yaml`), the Groq model is `openai/gpt-oss-20b` (with `LLM_MODE` toggleable) and the updated suite has **85** passing tests.

---

## 4. Tough Examiner Viva Q&A (Ready-to-Use Answers)

**Q1: Why is there no PostgreSQL/MongoDB database in Noetrix? Isn't a real ATS supposed to store resumes?**  
> *Noetrix is a privacy-first ATS simulation and screening engine. Resumes contain sensitive PII (names, emails, phones, employment history). By keeping the backend 100% stateless and storing working state only in browser `sessionStorage`, we eliminate server-side data breach liability, GDPR/retention overhead, and cross-session leakage. A recruiter can still export an audit-ready CSV or a candidate can export a PDF at the end of the session.*

**Q2: How does your Next.js frontend talk to FastAPI without CORS or trailing-slash bugs?**  
> *`noetrix/frontend/lib/api.ts` reads `NEXT_PUBLIC_API_URL`, strips trailing slashes defensively with `.replace(/\/+$/, "")`, and falls back to relative `/api/...` routes proxied by `next.config.ts` rewrites in local dev. On the backend, `app/main.py` configures FastAPI's `CORSMiddleware` using `ALLOWED_ORIGINS` and `ALLOWED_ORIGIN_REGEX` (`https://.*\.vercel\.app`) rather than a wildcard `*`.*

**Q3: What happens if 50 resumes are uploaded in Recruiter mode? Won't that overload Render?**  
> *First, the frontend enforces a `MAX_RESUMES = 50` cap and parses resumes sequentially with a live progress bar so each `/api/parse` request handles one file (`<= 5 MB`), isolating any corrupted PDF into `failedUploads` without crashing the batch. Second, once parsed, `/api/rank` runs all 50 `ParsedResume` JSON payloads in a single fast deterministic pass in memory.*

**Q4: Why separate `requirements.txt` and `requirements-dev.txt`?**  
> *Production Docker/Render builds install only `requirements.txt` to minimize image size and boot latency, keeping test dependencies like `pytest` isolated in `requirements-dev.txt`.*

**Q5: How does the MCP server stay compatible with Claude Desktop / Cursor / Antigravity?**  
> *MCP `stdio` transport uses `stdout` strictly for JSON-RPC frames. Any stray print or TensorFlow oneDNN banner on `stdout` breaks the protocol. In `app/mcp_server.py`, we route Python `logging` strictly to `sys.stderr`, disable noisy TensorFlow logs, and reuse the exact same deterministic scorer (`score_resume_against_jd`) and 6-tier ranker (`rank_resumes_batch`) as the REST API.*

**Q6: What did you fix during your final pre-viva audit?**  
> *We cleaned up 640 MB of contextual build-time clones/duplicates, fixed a broken `/candidate/setup` link on the landing page, aligned the landing page team cards with the official project roles, unified `/api/parse` `.txt` handling with full `parse_resume_text()`, fixed MCP `rank_resumes` to use the real 6-tier tie-breaker instead of a placeholder multiplier, and isolated TensorFlow loading in `embeddings.py`.*

---

## 5. Individual Live Demo Checklist (2 Minutes)
1. Open `https://noetrix-api.onrender.com/api/health` and `/api/llm/health` (or `/docs` Swagger UI) to prove the Render API is live.
2. Open `https://noetrix-virid.vercel.app/` → show the two doors, click **Clear my data**, and open DevTools → Application → `Local Storage` (empty) vs `Session Storage` (populated only after scanning `sample_resume_alex_chen.pdf`).
3. Mention `Dockerfile`, `render.yaml`, and `vercel.json` to show automated CI/CD deploy wiring.
