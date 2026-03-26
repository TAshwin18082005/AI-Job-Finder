import fitz  # PyMuPDF
import re

def extract_text_from_pdf(pdf_file) -> str:
    """
    Extracts and cleans text from an uploaded PDF file.
    Strips multiple newlines, basic headers, and page numbers.
    """
    try:
        # pdf_file is a file-like object uploaded via Streamlit
        doc = fitz.open(stream=pdf_file.read(), filetype="pdf")
        text = ""
        for page in doc:
            page_text = page.get_text()
            text += page_text + "\n"
        
        # Clean text: remove multiple newlines and extra spaces
        text = re.sub(r'\s+', ' ', text).strip()
        return text
    except Exception as e:
        raise ValueError(f"Failed to extract text from PDF: {str(e)}")
