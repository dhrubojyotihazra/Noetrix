# Noetrix — Official Group Presentation Run Sheet (Dec 17)
**Final Deck:** `presentation/Noetrix_Group_Presentation.pptx` (`10` slides)  
**Strict Single-Turn Team Order (Whole Slides Only · No Returning Speakers):**  
`1. Adhiraj (Slides 1–3) -> 2. Isheeka (Slide 4) -> 3. Samprikta (Slide 5) -> 4. Tiyasha (Slide 6) -> 5. Dhrubojyoti (Slides 7–10)`  
**Target Runtime:** ~7.5 – 8 minutes + Live Demo & Q&A

---

## 1. Updates Applied Directly Inside `Noetrix_Group_Presentation.pptx`

1. **Zero Return Trips / Whole-Slide Continuity:** Reordered **System Architecture & Process Flow** (`Slide 7`) right before **Results & Conclusion** (`Slide 8`) so every one of the 5 members presents **once** on **whole consecutive slides**.
2. **Slide 1 (Cover):** Added all 5 member names, Student Codes (`BWU/BTD/23/...`), Roll Nos., and Industry Mentor (`Mr. Mahendra Dutta`).
3. **Slide 2 (Index):** Updated roadmap numbering (`05` Scoring → `06` Trust & Privacy → `07` Architecture → `08` Results, Team Roles & Conclusion).
4. **Slide 3 (Scope):** Updated skill scope bar to `136 taxonomy skills + 42 synonyms + TF-IDF`.
5. **Slide 6 *(was 7)* (Guardrails):** Corrected placement evidence tiers to match live `keyword_scorer.py` (`1.0×` Experience bullets · `0.8×` Projects & tech · `0.5×` Skills section · `0.3×` General raw text) and updated Groq model label to `openai/gpt-oss-20b`.
6. **Slide 7 *(was 5)* (Architecture):** Replaced stretched diagram with razor-sharp retina flowchart showing `Next.js 15 / React 19`, `FastAPI / Pydantic + MCP`, `all-MiniLM-L6-v2` + `TF-IDF Fallback (512 MB)`, and `Groq · openai/gpt-oss-20b`.
7. **Slide 8 (Results & Conclusion):** Replaced single `"Implementation & my role"` card with **`Team roles & shared architecture stack`** crediting all 5 teammates, and updated automated test count from `42` to **`86 automated tests passed`**.
8. **Slide 9 (References):** Updated `Next.js 14` → **`Next.js 15`**.

---

## 2. Strictly Sequential 5-Member Slide Division (Nobody Comes Up Twice!)

| Turn | Speaker | Whole Slides | Focus Area | Time | Spoken Hand-Off |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Adhiraj Das** | **1, 2, 3** | Cover + 5-member team intro, Index, Problem Statement & Objectives | `~75s` | *"I'll now invite **Isheeka** to show how candidates and recruiters interact with our Dual Portal."* |
| **2** | **Isheeka Mukhopadhyay** | **4** | Candidate & Recruiter Experience, `"What the ATS Sees"`, PDF/DOCX/TXT Ingestion | `~65s` | *"Next, **Samprikta** will explain the mathematical scoring core and Soft Knockout gate."* |
| **3** | **Samprikta De** | **5** | Explainable Scoring & Soft Knockout (6 dimensions, $S_{\text{sem}}$ clamp, $CR < 50\%$ gate) | `~75s` | *"Now **Tiyasha** will walk through our trust, privacy, and bounded AI guardrails."* |
| **4** | **Tiyasha Baidya** | **6** | Trust, Safety & Privacy Guardrails (Evidence tiers `1.0/0.8/0.5/0.3`, 6-tier key, Zero-Fab GenAI pipeline, Stateless privacy) | `~75s` | *"Finally, **Dhrubojyoti** will present our end-to-end architecture, team roles, empirical results, and live demo."* |
| **5** | **Dhrubojyoti Hazra** *(Lead)* | **7, 8, 9, 10** | System Architecture, Empirical Results (`2,000` evals, `86` tests), Team Contributions, Boundaries, References & Demo | `~95s` | Invites panel to inspect `noetrix-virid.vercel.app` & `/docs` + opens Team Q&A |

---

## 3. Exact Spoken Scripts (One Clean Turn Per Member)

### Turn 1 — Adhiraj Das (`Slides 1, 2, 3` · ~75s)
- **Slide 1:** *"Respected faculty, examiners, and our industry mentor Mr. Mahendra Dutta — good morning. I am **Adhiraj Das**, and together with Dhrubojyoti, Isheeka, Samprikta, and Tiyasha, we present **Noetrix**: an explainable resume screening and tailoring platform built during our Brainware University industrial internship at Ardent Computech Pvt. Ltd."*
- **Slide 2:** *"We will walk through the hiring problem and engineering goals, Candidate and Recruiter portals, our deterministic scoring rubric, trust and GenAI guardrails, full cloud architecture, empirical results with team contributions, and references."*
- **Slide 3:** *"Conventional ATS tools create four real problems: candidates get silent rejections with zero feedback; keyword stuffing tricks naive filters; college prestige biases rankings; and letting unguarded generative AI rewrite resumes risks inventing fake numbers or skills—which motivated the Zero-Fabrication Tailoring and ATS-safe PDF Export features I built. Our five engineering objectives address all four across PDF, DOCX, and TXT using deterministic scoring plus PII-safe GenAI validation. **Isheeka** will now show the Dual Portal experience."*

### Turn 2 — Isheeka Mukhopadhyay (`Slide 4` · ~65s)
- **Slide 4:** *"Thank you, Adhiraj. I am **Isheeka Mukhopadhyay**, and I engineered the Document Parsing pipeline feeding both portals. On the **Candidate Door**, a job seeker uploads PDF, DOCX, or TXT and immediately sees **'What the ATS Sees'**—extracted contact fields, right-aligned work dates, joined multi-line bullets, and structural checks for two-column sidebars or tables—alongside six subscores and factual rewrite suggestions. On the **Recruiter Door**, hiring teams share that exact deterministic engine: customizing weights, screening up to 50 resumes together, auditing candidate dossiers, and exporting CSV shortlists while human review stays final. **Samprikta** will now walk through our scoring formulas."*

### Turn 3 — Samprikta De (`Slide 5` · ~75s)
- **Slide 5:** *"Thank you, Isheeka. I am **Samprikta De**, and I built the Deterministic Scoring Engine and Batch Ranker. Six normalized metrics produce `S_raw`: Keyword Match (`30%` via placement + 42 synonyms), Semantic Fit (`20%` via MiniLM cosine alignment), Experience (`20%` merging overlapping job dates + action verbs), prestige-free Education (`10%`), Quantified Impact (`10%`), and Format Hygiene (`10%`). Notice `S_sem`: raw cosine in `[0.15, 0.65]` maps linearly onto `[0, 100]`. Crucially, our **50% Must-Have Gate** checks contextual proof outside bare skills lists: if coverage ratio `CR < 0.50`, `S_final` caps at `50` in the Weak band regardless of padding. **Tiyasha** will now explain our trust, GenAI, and privacy guardrails."*

### Turn 4 — Tiyasha Baidya (`Slide 6` · ~75s)
- **Slide 6:** *"Thank you, Samprikta. I am **Tiyasha Baidya**, and I worked on GenAI Guardrails, Privacy, and Fairness. On the left, anti-stuffing rules reward applied evidence over counts—`1.0x` for work bullets, `0.8x` for project tech, `0.5x` for standalone skills, and `0.3x` for raw text—while breaking ranking ties via a reproducible 6-tier `SortKey`. In the center, Adhiraj's bullet tailoring never calls Groq unguarded: (1) PII redaction strips names, emails, phones, URLs, and demographic fields while sparing years like `2021-2023`; (2) Groq (`gpt-oss-20b`, `temp=0`) proposes an XYZ upgrade; (3) our Zero-Fabrication Validator rejects any added numbers, unconfirmed skills, or reversed meanings; and (4) rejected rewrites fall back cleanly to 21 deterministic rules. On the right, zero server databases and prestige-free scoring keep hiring fair and ephemeral. **Dhrubojyoti** will close with architecture, benchmarks, and live demo."*

### Turn 5 — Dhrubojyoti Hazra (`Slides 7, 8, 9, 10` · ~95s + Live Demo)
- **Slide 7:** *"Thank you, Tiyasha. I am **Dhrubojyoti Hazra**, and I led System Architecture and Deployment. Connecting all those stages together, our Next.js 15 frontend on Vercel keeps tab state in `sessionStorage` and calls our stateless FastAPI + Pydantic layer on Render (also exposed as a 7-tool MCP server). Scoring runs purely in deterministic Python paired with MiniLM locally—and switches seamlessly to a calibrated low-RAM TF-IDF + topic cosine fallback on Render's 512 MB tier so cloud containers never OOM-crash—while Generative AI operates exclusively along the PII-redacted yellow guardrail branch."*
- **Slide 8:** *"Across `2,000` evaluation runs (`40` resumes × `50` repetitions), Noetrix achieved **`0.000` score variance**, **`42.4 ms`** core latency per resume, **`0.892 s`** per 20-CV batch, and **`86 / 86` passing automated tests** (`0/20` post-validation hallucinations). Here is our team ownership: myself on architecture, FastAPI, Render/Vercel, and MCP; **Isheeka** on PDF/DOCX/TXT parsing; **Samprikta** on the 6-metric scorer and tie-break ranker; **Adhiraj** on Zero-Fabrication tailoring and ReportLab PDF export; and **Tiyasha** on the Groq gateway, PII redaction, and fairness—with honest scope notes for English technical roles and OCR for scanned PDFs."*
- **Slides 9 & 10:** *"Built on Sentence-BERT, scikit-learn, `all-MiniLM-L6-v2`, Next.js 15, FastAPI, Groq, and ReportLab, our live deployment at `noetrix-virid.vercel.app`, API docs, and GitHub repo are ready for your questions or a live walkthrough. Thank you!"*

---

## 4. Q&A Routing Cheat Sheet (Direct to Owner Immediately)

- **"Why stateless / Render 512 MB fallback / CORS / MCP?"** → **Dhrubojyoti**
- **"How does column detection / right-aligned date splitting / `C++` boundary matching work?"** → **Isheeka**
- **"Why 30/20/20/10/10/10 weights / `[0.15, 0.65]` clamp / overlapping tenure / tie-breaker?"** → **Samprikta**
- **"How do you block invented metrics / demo the Diff Modal or single-column PDF export?"** → **Adhiraj**
- **"Why not score with LLM / how does phone regex keep `2021-2023` / SHA-256 cache & 429 retry?"** → **Tiyasha**
