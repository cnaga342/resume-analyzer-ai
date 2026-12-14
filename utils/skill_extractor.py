"""Skill keyword extraction."""

import re
from collections import defaultdict


SKILL_KEYWORDS = [
    "python", "java", "javascript", "typescript", "sql", "mysql", "postgresql",
    "mongodb", "redis", "html", "css", "react", "angular", "vue", "node.js",
    "express", "django", "flask", "fastapi", "spring", "spring boot",
    "machine learning", "deep learning", "nlp", "tensorflow", "pytorch",
    "scikit-learn", "pandas", "numpy", "git", "github", "docker", "kubernetes",
    "aws", "azure", "gcp", "linux", "rest api", "graphql", "agile", "scrum",
    "tableau", "power bi", "excel", "jira", "ci/cd",
]


def extract_skills(text: str) -> set[str]:
    if not text:
        return set()

    normalized = re.sub(r"[^\w.+/#-]+", " ", text.lower())
    found = set()

    for skill in SKILL_KEYWORDS:
        pattern = r"(?<!\w)" + re.escape(skill) + r"(?!\w)"
        if re.search(pattern, normalized):
            found.add(skill)

    return found


def compare_skills(resume_text: str, job_description: str) -> dict[str, list[str]]:
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    return {
        "matched": sorted(resume_skills & job_skills),
        "missing": sorted(job_skills - resume_skills),
        "resume_only": sorted(resume_skills - job_skills),
    }