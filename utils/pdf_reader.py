"""PDF resume text extraction."""

from io import BytesIO

import fitz


def extract_text(pdf_bytes: bytes) -> str:
    if not pdf_bytes:
        return ""

    with fitz.open(stream=BytesIO(pdf_bytes), filetype="pdf") as document:
        pages = [page.get_text("text") for page in document]

    return "\n".join(pages).strip()