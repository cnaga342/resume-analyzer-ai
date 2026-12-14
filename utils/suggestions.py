"""Resume improvement suggestions."""

from utils.skill_extractor import compare_skills


def generate_suggestions(resume_text: str, job_description: str) -> list[str]:
    comparison = compare_skills(resume_text, job_description)
    suggestions = []

    if comparison["missing"]:
        suggestions.append(
            "Add these relevant skills only if you genuinely have experience with them: "
            + ", ".join(comparison["missing"])
        )

    if len(resume_text.strip()) < 800:
        suggestions.append(
            "Expand your experience sections with measurable achievements and more project details."
        )

    if not any(char.isdigit() for char in resume_text):
        suggestions.append(
            "Use quantified results (percentages, revenue, users, response time, or project scale)."
        )

    if "action" not in resume_text.lower():
        suggestions.append(
            "Start bullet points with strong action verbs such as Built, Improved, Automated, or Led."
        )

    if not suggestions:
        suggestions.append(
            "Your resume closely covers the job requirements. Tailor the summary and key achievements to the role."
        )

    return suggestions