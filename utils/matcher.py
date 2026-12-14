"""Resume and job-description matching."""

import re

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#./-]+", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def calculate_match_score(resume_text: str, job_description: str) -> float:
    resume_text = normalize_text(resume_text)
    job_description = normalize_text(job_description)

    if not resume_text or not job_description:
        return 0.0

    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    vectors = vectorizer.fit_transform([resume_text, job_description])
    score = cosine_similarity(vectors[0], vectors[1])[0][0]
    return round(max(0.0, min(float(score), 1.0)) * 100, 1)