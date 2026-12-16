# Noetrix — Official Group Presentation Run Sheet (Dec 17)
**Deck:** Brainware University 10-Slide Industrial Internship Presentation (`PROJ-CSD781`)  
**Team Order (Starts with Adhiraj Das):** `Adhiraj -> Isheeka -> Dhrubojyoti -> Samprikta -> Tiyasha -> Dhrubojyoti (Lead Wrap & Demo)`  
**Target Runtime:** ~7.5 – 8 minutes + Live Demo & Q&A

---

## 1. Urgent Edits Needed Before Presenting Together (Editable PPTX / Source)

Because your 10-slide file currently lists only Dhrubojyoti on Slide 1 and Slide 8, apply these exact edits before tomorrow:

### A. Slide 1 (Cover) — Add All 5 Team Members
Replace `Dhrubojyoti Hazra • BWU/BTD/23/015 • Roll No. 23010333015` with the full group block:

> **Dhrubojyoti Hazra** (`BWU/BTD/23/015` · `23010333015`) · **Isheeka Mukhopadhyay** (`BWU/BTD/23/042` · `23010333041`) · **Samprikta De** (`BWU/BTD/23/056` · `23010333055`)  
> **Adhiraj Das** (`BWU/BTD/23/009` · `23010333009`) · **Tiyasha Baidya** (`BWU/BTD/23/025` · `23010333025`)  
> *Industry Mentor: Mr. Mahendra Dutta (Ardent Computech Pvt. Ltd.)*

### B. Slide 8 (`Results & Conclusion`) — Convert Left Card to `Team Roles & Tech Stack`
Replace the `Implementation & my role` box text with this compact team ownership card:

> **Team roles & shared stack**  
> **Dhrubojyoti (`015` · Lead):** System Architecture, FastAPI, Vercel/Render, MCP  
> **Isheeka (`042`):** Document Parsing (`pdfplumber`, DOCX, Layout Detection)  
> **Samprikta (`056`):** 6-Metric Scorer, MiniLM / TF-IDF Fallback & 6-Tier Ranker  
> **Adhiraj (`009`):** Bullet Tailoring, Zero-Fabrication Validator & PDF Export  
> **Tiyasha (`025`):** Groq Gateway (`temp=0`), PII Redaction & Fairness  
> **Stack:** `Next.js 15 · React 19 · FastAPI · MiniLM · Groq · ReportLab`

### C. Quick Accuracy Updates Across Slides (If Editable)
- **Slide 8 bottom caption:** Change `42 automated tests passed` → **`86 automated tests passed`** (actual verified count in `main`).
- **Slide 7 left card (`Evidence over keyword count`):** Change to `Experience bullets 1.0x | Projects 0.8x | Skills 0.5x | General 0.3x`.
- **Slide 5 diagram:** Update `Next.js 14 / React 18` → `Next.js 15 / React 19` and `LLaMA 3.3 70B` → `openai/gpt-oss-20b`.
- **Slide 3 bottom bar:** Mention `136+ taxonomy skills & TF-IDF` (or defend `136` + `42` synonyms + dynamic TF-IDF in Q&A).

---

## 2. Cleanest 5-Member Slide Division & Exact Handoffs

This sequence starts with **Adhiraj Das**, matches every speaker strictly to the code modules they built, follows Slides `1 -> 10` in order, and finishes with the Team Lead wrapping Results & Live Demo:

| Turn | Speaker | Slides | Focus Area | Time | Next Handoff |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Adhiraj Das** | **1, 2, 3** | Title, Team Intro, Index, Problem Statement & Objectives | `~80s` | *"I'll hand over to Isheeka to walk through our two user portals and parsing experience."* |
| **2** | **Isheeka Mukhopadhyay** | **4** | Candidate & Recruiter Doors, "What the ATS Sees", PDF/DOCX/TXT Ingestion | `~65s` | *"Now Dhrubojyoti will explain the decoupled system architecture underneath both portals."* |
| **3** | **Dhrubojyoti Hazra** | **5** | Decoupled 3-Tier Architecture, Dual Paths (Deterministic vs GenAI), Deployment | `~65s` | *"Next, Samprikta will break down the exact mathematical formulas in our scoring core."* |
| **4** | **Samprikta De** | **6 + 7 (Left & Bottom)** | 6 Metrics, Cosine Mapping, 50% Gate, Evidence Weights & 6-Tier Tie-Break Key | `~85s` | *"Now Tiyasha will explain how we guard GenAI outputs, privacy, and fairness."* |
| **5** | **Tiyasha Baidya** | **7 (Center & Right)** | Guardrailed Rewriting, PII Redaction, Zero-Fabrication Checks, Stateless Privacy | `~70s` | *"Finally, Dhrubojyoti will summarize our empirical results, team contributions, and live demo."* |
| **6** | **Dhrubojyoti Hazra** *(Lead Wrap)* | **8, 9, 10** | Empirical Results (`2,000` evals, `86` tests), Team Roles, Boundaries, References & Demo | `~75s` | Transition into live `noetrix-virid.vercel.app` walkthrough + Team Q&A |

*(If your panel requires strictly one speaking slot per person with zero Lead Wrap, simply move **Adhiraj** or **Tiyasha** into Slide 8–10, OR move Slide 5 right before Slide 8; however, the **Lead Wrap** above keeps Slides `1 -> 10` strictly in order while keeping Dhrubojyoti on Architecture `Slide 5` + Closing `8–10`.)*

---

## 3. Exact Spoken Scripts Per Turn (Copy-Ready Group Flow)

### Turn 1 — Adhiraj Das (`Slides 1, 2, 3` · ~80s)
- **Slide 1:** *"Respected faculty, panel members, and our industry mentor Mr. Mahendra Dutta — good morning. I am **Adhiraj Das**, and alongside my teammates Dhrubojyoti, Isheeka, Samprikta, and Tiyasha, we present **Noetrix**: an explainable resume screening and tailoring platform built during our Brainware University industrial internship at Ardent Computech Pvt. Ltd."*
- **Slide 2:** *"Over the next few minutes, we will cover the internship hiring problem, our Candidate and Recruiter portals, the decoupled system architecture, exact scoring mathematics, privacy and zero-fabrication guardrails, and empirical benchmarks."*
- **Slide 3:** *"Conventional ATS tools fail four ways: applicants receive opaque rejections without knowing why; keyword stuffing can game naive counters; university prestige creates unfair bias; and letting unguarded generative AI rewrite resumes often invents fake numbers or skills—which directly motivated the Zero-Fabrication Tailoring and ATS-safe PDF Export engine I built. To solve all four, we designed Noetrix around reproducible scoring, contextual proof of mandatory skills, prestige-free education, bounded validation, and ephemeral memory. Now **Isheeka** will show how both users experience the platform."*

### Turn 2 — Isheeka Mukhopadhyay (`Slide 4` · ~65s)
- **Slide 4:** *"Thank you, Adhiraj. I am **Isheeka Mukhopadhyay**, and I worked on the Document Parsing pipeline feeding both sides of our Dual Portal. On the **Candidate Door**, an applicant uploads a PDF, DOCX, or TXT resume, immediately inspects **'What the ATS Sees'**—showing extracted contact fields, right-aligned company dates, wrapped bullets, and layout hazards like two-column sidebars or tables—before reviewing six dimension scores and verified bullet suggestions. On the **Recruiter Door**, hiring teams share that exact deterministic engine: tuning metric weights, batch screening up to 50 resumes at once, inspecting candidate dossiers, and exporting clean CSV shortlists. Now **Dhrubojyoti** will walk through the full architecture under the hood."*

### Turn 3 — Dhrubojyoti Hazra (`Slide 5` · ~65s)
- **Slide 5:** *"Thank you, Isheeka. I am **Dhrubojyoti Hazra**, and I led System Architecture and Deployment. The defining design decision in Noetrix is isolating deterministic scoring from generative AI. Users interact through a Next.js 15 frontend on Vercel that holds session state solely in browser `sessionStorage` with zero server database. Requests flow to our stateless FastAPI and Pydantic service layer on Render. From there, scoring executes strictly inside our deterministic core backed by Sentence-BERT (`all-MiniLM-L6-v2`) locally and a calibrated low-RAM TF-IDF + topic fallback on Render's 512 MB tier—plus a 7-tool stdio MCP interface. Meanwhile, any Generative AI request takes the bottom guarded lane: PII redaction -> Groq (`temperature=0`, strict schema) -> deterministic validation -> rule fallback. **Samprikta** will now explain our scoring math."*

### Turn 4 — Samprikta De (`Slide 6` + `Slide 7 Left & Bottom` · ~85s)
- **Slide 6:** *"Thank you, Dhrubojyoti. I am **Samprikta De**, and I built the Deterministic Scoring Engine and Ranker. Six normalized metrics produce `S_raw`: Keyword Match (`30%`), Semantic Fit (`20%`), Experience (`20%` with overlapping job intervals merged), prestige-free Education (`10%`), Quantified Impact (`10%`), and Format Hygiene (`10%`). Semantic cosine similarity in `[0.15, 0.65]` scales linearly onto `[0, 100]` (`S_sem`). Critically, we enforce a **50% Must-Have Gate**: if fewer than half of mandatory skills have contextual proof outside the bare skills list, `S_final` is capped at `50` in the Weak band."*
- **Slide 7 (Left & Bottom):** *"Looking at the left panel, we fight keyword stuffing by rewarding placement evidence rather than raw keyword count: applied experience bullets carry `1.0x` credit (and `0.8x` for project evidence in our codebase), while unbacked skills lists drop down (`0.5x` skills / `0.3x` general text in calibrated code). At the bottom, ties break reproducibly via our 6-tier `SortKey` tuple (`final score -> must-have coverage -> keywords -> experience -> impact -> upload order`). **Tiyasha** will now walk through our AI guardrails and privacy design."*

### Turn 5 — Tiyasha Baidya (`Slide 7 Center & Right` · ~70s)
- **Slide 7 (Center & Right):** *"Thank you, Samprikta. I am **Tiyasha Baidya**, and I owned GenAI Guardrails, Privacy, and Fairness. In the center column, candidate bullet rewriting never hits Groq unprotected: (1) our PII redactor strips names, emails, phones, URLs, and demographic lines while preserving work years like `2021-2023`; (2) Groq (`temp=0`, strict JSON schema) suggests a cleaner XYZ bullet; (3) Adhiraj's Zero-Fabrication Validator deterministically rejects any invented numbers, dropped metrics, unconfirmed skills, or reversed meanings; and (4) any failed check falls back safely to our 21 deterministic active-verb rules while keeping the human candidate in control of every diff. On the right, strict request-scoped memory and prestige-free rules ensure privacy and fairness by design. **Dhrubojyoti** will wrap up our results and live demo."*

### Turn 6 — Dhrubojyoti Hazra (`Slides 8, 9, 10` · ~75s + Live Demo)
- **Slide 8:** *"To close, across `2,000` evaluation runs (`40` resumes × `50` repetitions), Noetrix achieved **`0.000` score variance**, **`42.4 ms`** core scoring latency, **`0.892 s`** per 20-resume batch, and **`86 / 86` passing automated tests** (`0/20` post-validation hallucinations in `eval_genai.py`). Every teammate built a critical pillar: **Dhrubojyoti** on architecture, APIs, MCP, and Vercel/Render deployment; **Isheeka** on `pdfplumber`/DOCX/TXT parsing; **Samprikta** on the 6-metric scorer and 6-tier ranker; **Adhiraj** on Zero-Fabrication XYZ tailoring and single-column ReportLab PDF export; and **Tiyasha** on PII redaction, Groq gateway resilience, and fairness. We also document honest scope boundaries—English technical roles and OCR for scanned PDFs."*
- **Slides 9 & 10:** *"Grounded in Sentence-BERT, scikit-learn, and `all-MiniLM-L6-v2` (Slide 9), our live deployment on Vercel (`noetrix-virid.vercel.app`), Render Swagger API, and GitHub repository are ready for questions or a quick live demonstration. Thank you!"*

---

## 4. Q&A Routing Cheat Sheet (Never Talk Over Each Other!)
When the panel asks a question during Group Q&A, direct it immediately to the owner:

- **"Why stateless / how deployed on Render 512 MB / CORS / MCP?"** → **Dhrubojyoti**
- **"How does PDF column detection / right-aligned date / `C++` parsing work?"** → **Isheeka**
- **"Why 30/20/20/10/10/10 weights / `[0.15, 0.65]` clamp / overlapping dates / tie-breaker?"** → **Samprikta**
- **"How do you prevent invented metrics / demo the Diff Modal or PDF export?"** → **Adhiraj**
- **"Why not score with LLM / how does phone redaction spare `2021-2023` / cache & rate-limit?"** → **Tiyasha**
