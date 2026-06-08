import pdfplumber
from docx import Document
from loguru import logger

def parse_pdf(file_path):

    text = ""

    try:
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                text += page.extract_text() or ""

        return text

    except Exception as e:
        logger.error(f"PDF parsing failed: {str(e)}")
        return None


def parse_docx(file_path):

    try:
        doc = Document(file_path)

        text = "\n".join(
            [p.text for p in doc.paragraphs]
        )

        return text

    except Exception as e:
        logger.error(f"DOCX parsing failed: {str(e)}")
        return None
    
    
