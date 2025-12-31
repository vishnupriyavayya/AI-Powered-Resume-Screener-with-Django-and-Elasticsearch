from pdfminer.high_level import extract_text
from docx import Document
import os


def extract_text_from_resume(file_path):
    """
    Extracts text from PDF or DOCX resume files.
    """
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        return extract_text(file_path)

    elif ext == ".docx":
        doc = Document(file_path)
        return "\n".join([p.text for p in doc.paragraphs])

    else:
        return ""
