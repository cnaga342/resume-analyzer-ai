# Resume Analyzer AI

An AI-assisted Streamlit app that compares a PDF resume with a job description.

## Setup

```powershell
cd resume-analyzer-ai
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

Open `http://localhost:8501` in a browser.

## Features

- PDF resume text extraction
- TF-IDF cosine-similarity match score
- Required skill detection
- Missing skill suggestions
- Resume improvement recommendations
