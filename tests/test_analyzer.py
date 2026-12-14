from utils.matcher import calculate_match_score
from utils.skill_extractor import compare_skills, extract_skills
from utils.suggestions import generate_suggestions


def test_extract_skills():
    skills = extract_skills("Experienced in Python, SQL, Docker and FastAPI")
    assert {"python", "sql", "docker", "fastapi"} <= skills


def test_compare_skills():
    comparison = compare_skills(
        "Python and SQL developer",
        "Python, SQL, Docker and AWS",
    )
    assert comparison["matched"] == ["python", "sql"]
    assert comparison["missing"] == ["aws", "docker"]


def test_match_score():
    score = calculate_match_score(
        "Python developer with SQL and Docker experience",
        "Python developer needed with SQL and Docker",
    )
    assert 0 <= score <= 100
    assert score > 50


def test_empty_text_match_score():
    assert calculate_match_score("", "Python") == 0


def test_generate_suggestions():
    suggestions = generate_suggestions("Python developer", "Python, Docker, AWS")
    assert suggestions