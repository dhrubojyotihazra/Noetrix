"""Sentence embeddings using sentence-transformers (all-MiniLM-L6-v2) with lazy loading."""

import logging
import os
import numpy as np

# Prevent transformers from importing heavy TensorFlow runtime when only PyTorch is used
os.environ.setdefault("USE_TF", "0")
os.environ.setdefault("TRANSFORMERS_NO_TF", "1")
os.environ.setdefault("TOKENIZERS_PARALLELISM", "false")

logger = logging.getLogger(__name__)

_MODEL = None
_MODEL_LOAD_FAILED = False


def _is_memory_constrained() -> bool:
    """Detect constrained cloud containers (e.g. Render 512 MB free tier) where PyTorch+MiniLM would OOM-kill."""
    mode = os.getenv("SEMANTIC_MODE", "auto").strip().lower()
    if mode == "tfidf":
        return True
    if mode == "minilm":
        return False

    # Render injects RENDER=true; free tier has 512 MB RAM and SIGKILLs PyTorch + MiniLM loads
    if os.getenv("RENDER", "").strip().lower() == "true":
        return True

    # Check Linux cgroup memory limit (< 1.2 GB)
    for cg_path in ("/sys/fs/cgroup/memory.max", "/sys/fs/cgroup/memory/memory.limit_in_bytes"):
        try:
            with open(cg_path, "r", encoding="utf-8") as f:
                raw = f.read().strip()
                if raw.isdigit() and int(raw) < 1_200_000_000:
                    return True
        except Exception:
            pass
    return False


def get_embedding_model():
    """Lazy load the sentence transformer model with meta-tensor and OOM protection."""
    global _MODEL, _MODEL_LOAD_FAILED
    if _MODEL is not None:
        return _MODEL
    if _MODEL_LOAD_FAILED:
        return None

    if _is_memory_constrained():
        logger.info("Memory-constrained environment detected; using calibrated TF-IDF+char-ngram semantic mode.")
        _MODEL_LOAD_FAILED = True
        return None

    try:
        import torch
        from sentence_transformers import SentenceTransformer
        logger.info("Loading sentence-transformers model 'all-MiniLM-L6-v2'...")
        # Use low_cpu_mem_usage=False to prevent PyTorch 2.6+ meta-tensor copy error
        _MODEL = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2", device="cpu", model_kwargs={"low_cpu_mem_usage": False})
        return _MODEL
    except Exception as e:
        logger.warning(f"Could not load SentenceTransformer (falling back to calibrated TF-IDF cosine mode): {e}")
        _MODEL_LOAD_FAILED = True
        return None


# Lightweight occupational/technical topic lexicons used only when high-RAM neural embeddings are disabled
_DOMAIN_TOPICS: dict[str, set[str]] = {
    "software_eng": {
        "software", "code", "coding", "programming", "developer", "engineer", "engineering",
        "backend", "frontend", "fullstack", "api", "apis", "microservice", "microservices",
        "architecture", "system", "systems", "stack", "stacks", "git", "testing", "debug",
        "maintenance", "algorithm", "algorithms", "database", "sql", "linux", "server", "technical",
    },
    "ai_ml": {
        "machine", "learning", "deep", "neural", "pytorch", "tensorflow", "scikit", "sklearn",
        "pandas", "numpy", "model", "models", "training", "inference", "nlp", "transformer",
        "transformers", "llm", "llms", "ai", "ml", "predictive", "classification", "vision",
    },
    "data_analytics": {
        "data", "analytics", "analyst", "dataset", "datasets", "etl", "warehouse", "pipeline",
        "pipelines", "dashboard", "dashboards", "bi", "tableau", "statistics", "statistical",
        "metrics", "visualization", "reporting", "query", "queries", "records", "cohort",
    },
    "cloud_devops": {
        "cloud", "aws", "azure", "gcp", "docker", "kubernetes", "container", "containerized",
        "ci", "cd", "devops", "terraform", "deployment", "deploy", "deployed", "infrastructure",
        "scalable", "distributed", "latency", "throughput", "redis", "fastapi", "flask",
    },
    "sales_business": {
        "sales", "account", "accounts", "client", "clients", "customer", "customers", "crm",
        "revenue", "leads", "lead", "inbound", "outbound", "negotiation", "quota", "closing",
        "closed", "deal", "deals", "marketing", "business", "corporate", "stakeholder",
    },
    "finance_ops": {
        "finance", "financial", "accounting", "audit", "budget", "forecasting", "tax",
        "compliance", "procurement", "inventory", "logistics", "supply", "operations",
        "operational", "payroll", "invoice",
    },
    "product_design": {
        "product", "roadmap", "ux", "ui", "figma", "wireframe", "prototype", "accessibility",
        "design", "designer", "user", "research", "usability", "sprint", "agile",
    },
    "healthcare_bio": {
        "clinical", "patient", "patients", "medical", "healthcare", "hospital", "nursing",
        "nurse", "diagnosis", "therapy", "pharma", "pharmaceutical", "biology", "genomics",
    },
    "hr_edu_legal": {
        "recruiting", "recruitment", "talent", "onboarding", "curriculum", "teaching",
        "professor", "legal", "contract", "contracts", "regulatory", "policy", "counsel",
    },
}

_CV_FILLER_STOPWORDS = {
    "year", "years", "experience", "experienced", "work", "worked", "working", "team",
    "using", "used", "across", "including", "general", "various", "tasks", "task", "role",
    "position", "company", "organization", "assisted", "assist", "helped", "related",
}


def _domain_topic_cosine(text1: str, text2: str) -> float:
    """Compute cosine similarity over coarse domain-topic histograms to resolve vocabulary mismatch."""
    import re
    t1_tokens = re.findall(r"[a-z0-9]+", text1.lower())
    t2_tokens = re.findall(r"[a-z0-9]+", text2.lower())
    v1 = np.array([sum(1.0 for tok in t1_tokens if tok in vocab) for vocab in _DOMAIN_TOPICS.values()], dtype=float)
    v2 = np.array([sum(1.0 for tok in t2_tokens if tok in vocab) for vocab in _DOMAIN_TOPICS.values()], dtype=float)
    n1, n2 = float(np.linalg.norm(v1)), float(np.linalg.norm(v2))
    if n1 == 0.0 or n2 == 0.0:
        return 0.0
    return float(np.dot(v1, v2) / (n1 * n2))


def _lightweight_semantic_similarity(text1: str, text2: str) -> float:
    """Calibrated low-RAM fallback combining unigram TF-IDF, char n-grams, and domain-topic cosine."""
    try:
        from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS, TfidfVectorizer
        from sklearn.metrics.pairwise import cosine_similarity

        stop_words = list(ENGLISH_STOP_WORDS | _CV_FILLER_STOPWORDS)
        vec_uni = TfidfVectorizer(ngram_range=(1, 1), stop_words=stop_words, sublinear_tf=True)
        mat_uni = vec_uni.fit_transform([text1, text2])
        cos_uni = float(cosine_similarity(mat_uni[0:1], mat_uni[1:2])[0][0])

        vec_char = TfidfVectorizer(analyzer="char_wb", ngram_range=(3, 5), sublinear_tf=True)
        mat_char = vec_char.fit_transform([text1, text2])
        cos_char = max(0.0, float(cosine_similarity(mat_char[0:1], mat_char[1:2])[0][0]) - 0.12)

        cos_topic = _domain_topic_cosine(text1, text2)

        # Calibrated to match MiniLM [0.10, 0.85] output range across strong, partial, tech-adjacent, and unrelated CVs
        calibrated_cos = min(0.95, max(0.10, cos_uni * 0.95 + cos_char * 0.45 + (cos_topic ** 0.5) * 0.42 + 0.05))
        return calibrated_cos
    except Exception:
        words1 = set(text1.lower().split()) - _CV_FILLER_STOPWORDS
        words2 = set(text2.lower().split()) - _CV_FILLER_STOPWORDS
        union = words1.union(words2)
        jaccard = float(len(words1.intersection(words2)) / len(union)) if union else 0.0
        return min(0.80, jaccard * 4.0 + 0.10)


def compute_semantic_similarity(text1: str, text2: str) -> float:
    """Compute semantic cosine similarity between two texts. Uses MiniLM with calibrated TF-IDF+char cosine fallback."""
    if not text1.strip() or not text2.strip():
        return 0.0

    model = get_embedding_model()
    if model is not None:
        try:
            # Truncate texts appropriately (approx 400 words per chunk)
            t1 = " ".join(text1.split()[:400])
            t2 = " ".join(text2.split()[:400])
            embeddings = model.encode([t1, t2])
            v1, v2 = embeddings[0], embeddings[1]
            norm1 = np.linalg.norm(v1)
            norm2 = np.linalg.norm(v2)
            if norm1 == 0 or norm2 == 0:
                return 0.0
            cos_sim = float(np.dot(v1, v2) / (norm1 * norm2))
            return max(0.0, min(1.0, cos_sim))
        except Exception as e:
            logger.warning(f"Error computing embedding similarity: {e}")

    return _lightweight_semantic_similarity(text1, text2)
