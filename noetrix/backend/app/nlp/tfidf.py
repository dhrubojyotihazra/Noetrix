"""TF-IDF keyword extraction and unigram/bigram overlap."""

import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer

from app.nlp.tokenizer import STOP_WORDS, word_boundary_match
from app.nlp.synonyms import normalize_term

# Load Taxonomy
TAXONOMY_PATH = Path(__file__).parent / "skills_taxonomy.json"
ALL_TAXONOMY_SKILLS: set[str] = set()

if TAXONOMY_PATH.exists():
    try:
        with open(TAXONOMY_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            for category_skills in data.values():
                for s in category_skills:
                    ALL_TAXONOMY_SKILLS.add(s.lower())
    except Exception:
        pass


GENERIC_NON_SKILLS = {
    "learning", "machine", "years", "year", "familiarity", "experience", "experienced",
    "model", "models", "qualifications", "qualification", "minimum", "relevant", "proficient",
    "proficiency", "skills", "skill", "ability", "strong", "understanding", "working",
    "knowledge", "required", "requirements", "basic", "preferred", "role", "team",
    "engineer", "engineering", "developer", "development", "work", "responsibilities",
    "duties", "including", "plus", "bonus", "candidate", "candidates", "degree", "field",
    "quantitative", "level", "looking", "join", "help", "train", "training", "applied",
    "services", "platforms", "solutions", "position", "associate", "junior", "senior",
    "lead", "principal", "staff", "intern", "internship", "technologies", "tools",
    "track", "record", "practical", "solid", "foundation", "hands", "hands-on", "build",
    # Additional generic words and junk n-gram tokens
    "using", "used", "use", "related", "requires", "require", "seeking", "seek", "time", "times",
    "inference", "science", "ci", "cd", "real", "high", "based", "environment", "environments",
    "production", "data", "system", "systems", "project", "projects", "methods", "techniques",
    "approaches", "tasks", "task", "pipeline", "pipelines", "stack", "stacks", "architecture",
    "architectures", "infrastructure", "infrastructures", "process", "processes", "code",
    "software", "hardware",
    # Boilerplate JD verbs/adjectives/nouns that are not technical skills
    "proven", "ship", "collaborate", "critical", "product", "features", "feature",
    "queries", "query", "response", "latency", "throughput", "scale", "improve",
    "building", "developing", "scaling", "designing", "architecting", "implementing",
    "maintaining", "writing", "automated", "modern", "responsive", "accessible",
    "third", "party", "unit", "integration", "clean", "end", "full", "core", "caching",
    "architect", "engineers", "developers", "assist"
}

# Stopword fragments produced if punctuation splits contractions (eliminates sklearn warning)
_CLEAN_STOP_WORDS = STOP_WORDS | {
    w.split("'")[0] for w in STOP_WORDS if "'" in w
} | {"ll", "re", "ve", "don", "doesn", "didn", "can", "isn", "wasn", "weren", "hasn", "haven", "hadn", "won", "wouldn", "shouldn", "couldn", "mustn", "aren", "shan", "let"}


def _matched_multiword_subfragments(found_skills: set[str]) -> set[str]:
    """Collect non-taxonomy sub-tokens of matched multi-part skills to block split fragments like 'scikit' or 'face'."""
    import re
    fragments: set[str] = set()
    for skill in found_skills:
        if any(sep in skill for sep in (" ", "-", "/", ".")):
            for tok in re.findall(r"[a-z0-9]+", skill.lower()):
                if len(tok) >= 2 and tok not in ALL_TAXONOMY_SKILLS:
                    fragments.add(tok)
                    fragments.add(f"{tok}s")
    return fragments


def _is_filtered_noun(phrase: str) -> bool:
    """Check if phrase consists of valid nouns or noun phrases, excluding verbs/participles/adverbs."""
    words = phrase.split()
    if any(w in _CLEAN_STOP_WORDS or w in GENERIC_NON_SKILLS for w in words):
        return False
    try:
        import nltk
        tags = nltk.pos_tag(words)
        # Reject verbs, adverbs, prepositions, conjunctions, pronouns, modals, adjectives
        if any(tag.startswith(("VB", "RB", "IN", "CC", "PRP", "MD", "JJ")) for _, tag in tags):
            return False
        # Head word (last token) must be a noun
        return tags[-1][1].startswith("NN")
    except Exception:
        verb_adj_endings = ("ing", "ed", "ly", "able", "ible")
        if any(w.endswith(verb_adj_endings) for w in words):
            return False
        return True


def extract_jd_keywords(jd_text: str, top_n: int = 20) -> list[str]:
    """Extract top domain skills and prominent unigrams/bigrams from JD, excluding generic words."""
    import re
    if not jd_text.strip():
        return []

    found_skills: set[str] = set()

    # 1. Match against known taxonomy skills
    lower_jd = jd_text.lower()
    for skill in ALL_TAXONOMY_SKILLS:
        if skill not in GENERIC_NON_SKILLS and (
            word_boundary_match(skill, lower_jd)
            or (skill == "rest api" and word_boundary_match("rest apis", lower_jd))
        ):
            found_skills.add(skill)

    # 2. Extract prominent n-grams via TF-IDF per line/clause so tokens never fuse across bullets/punctuation.
    # Run without pre-stripping stopwords so adjacent non-adjacent tokens never create synthetic bigrams.
    try:
        clauses = [
            c.strip()
            for c in re.split(r"[\n\r\.\;\:\!\?\(\)\[\]\/\|•]+|(?:\s+-\s+)|(?:^-\s*)", jd_text, flags=re.MULTILINE)
            if c.strip()
        ]
        if clauses:
            vectorizer = TfidfVectorizer(
                ngram_range=(1, 2),
                stop_words=None,
                max_features=2000
            )
            tfidf_matrix = vectorizer.fit_transform(clauses)
            feature_names = vectorizer.get_feature_names_out()
            scores = tfidf_matrix.max(axis=0).toarray()[0]

            sorted_indices = scores.argsort()[::-1]
            subfragments = _matched_multiword_subfragments(found_skills)
            for idx in sorted_indices:
                feat = feature_names[idx].strip().lower()
                words = feat.split()
                if len(feat) < 3 or feat.isnumeric():
                    continue
                if any(w in _CLEAN_STOP_WORDS or w in GENERIC_NON_SKILLS for w in words):
                    continue
                if any(len(w) < 3 for w in words):
                    continue
                if feat == "rest apis":
                    feat = "rest api"
                if feat not in ALL_TAXONOMY_SKILLS and any(w in subfragments for w in words):
                    continue
                # Avoid redundant bigram when both parts are already matched taxonomy skills
                if len(words) == 2 and all(w in found_skills for w in words):
                    continue

                if feat in ALL_TAXONOMY_SKILLS:
                    found_skills.add(feat)
                elif _is_filtered_noun(feat):
                    found_skills.add(feat)

                if len(found_skills) >= top_n:
                    break
    except Exception:
        pass

    # Ensure no generic non-skills or split multi-word fragments slip through
    subfragments = _matched_multiword_subfragments(found_skills)
    clean_skills = [
        s for s in found_skills
        if s not in GENERIC_NON_SKILLS
        and not (s not in ALL_TAXONOMY_SKILLS and any(w in subfragments for w in s.split()))
        and (s in ALL_TAXONOMY_SKILLS or _is_filtered_noun(s))
    ]
    return sorted(clean_skills)[:top_n]


def compute_keyword_overlap(keywords: list[str], text: str) -> tuple[list[str], list[str]]:
    """Determine matched and missing keywords against text using direct matches and synonyms."""
    from app.nlp.synonyms import get_synonyms
    lower_text = text.lower()
    matched = []
    missing = []
    for kw in keywords:
        all_variants = get_synonyms(kw)
        if any(word_boundary_match(variant, lower_text) for variant in all_variants):
            matched.append(kw)
        else:
            missing.append(kw)
    return matched, missing
