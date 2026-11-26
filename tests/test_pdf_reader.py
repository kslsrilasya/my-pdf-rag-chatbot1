from pathlib import Path
from rag.pdf_processor import extract_text_from_pdf

pdf_folder = Path("data/uploads")

pdf_files = list(pdf_folder.glob("*.pdf"))

if not pdf_files:
    print("No PDF found!")
else:
    pdf_path = pdf_files[0]

    print(f"Reading PDF: {pdf_path.name}\n")

    pages = extract_text_from_pdf(pdf_path)

    for page in pages:
        print(f"\n--- Page {page['page']} ---")
        print(page["text"][:1000])