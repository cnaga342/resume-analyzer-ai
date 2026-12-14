import streamlit as st

from utils.matcher import calculate_match_score
from utils.pdf_reader import extract_text
from utils.skill_extractor import compare_skills
from utils.suggestions import generate_suggestions


st.set_page_config(page_title="Resume Analyzer AI", page_icon="R", layout="wide")
st.title("Resume Analyzer AI")
st.write("Upload a resume and compare it with a job description.")

with st.sidebar:
    st.header("Analysis inputs")
    resume_file = st.file_uploader("Upload resume PDF", type=["pdf"])
    job_description = st.text_area("Job description", height=250)

if st.button("Analyze Resume", type="primary"):
    if resume_file is None:
        st.error("Please upload a resume PDF.")
    elif not job_description.strip():
        st.error("Please enter a job description.")
    else:
        try:
            resume_text = extract_text(resume_file.getvalue())
        except Exception as exc:
            st.error(f"Could not read PDF: {exc}")
        else:
            if not resume_text:
                st.error("No readable text found in the PDF.")
            else:
                score = calculate_match_score(resume_text, job_description)
                comparison = compare_skills(resume_text, job_description)
                suggestions = generate_suggestions(resume_text, job_description)

                st.subheader("Match score")
                st.progress(score / 100)
                st.metric("Resume match", f"{score:.1f}%")

                left, middle, right = st.columns(3)
                with left:
                    st.subheader("Matched skills")
                    st.write(", ".join(comparison["matched"]) or "No matched skills found")
                with middle:
                    st.subheader("Missing skills")
                    st.write(", ".join(comparison["missing"]) or "No missing skills found")
                with right:
                    st.subheader("Resume-only skills")
                    st.write(", ".join(comparison["resume_only"]) or "No additional skills found")

                st.subheader("Suggestions")
                for suggestion in suggestions:
                    st.write(f"- {suggestion}")

                with st.expander("Extracted resume text"):
                    st.text(resume_text)