import pymupdf
import re


def extract_text_from_pdf(pdf_path):
    """Extract and clean text from every page of a PDF."""

    document = pymupdf.open(pdf_path)

    pages = []

    for page_number, page in enumerate(document, start=1):
        text = page.get_text("text")

        # Clean unnecessary whitespace
        text = re.sub(r"[ \t]+", " ", text)
        text = re.sub(r"\n{3,}", "\n\n", text)
        text = text.strip()

        # Skip empty pages
        if text:
            pages.append({
                "page": page_number,
                "text": text
            })

    document.close()

    return pages