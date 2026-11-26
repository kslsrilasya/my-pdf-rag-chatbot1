from pathlib import Path

from rag.pdf_processor import extract_text_from_pdf
from rag.chunker import chunk_text

pdf_path = Path("data/uploads/HOME ASSIGNMENT 3.pdf")

# Step 1: Extract text from the PDF
pages = extract_text_from_pdf(pdf_path)

print("Pages extracted:", len(pages))

# Step 2: Split extracted text into chunks
chunks = chunk_text(pages)

print("Chunks created:", len(chunks))

# Step 3: Display the chunks
for chunk in chunks:
    print(f"\n--- Chunk {chunk['chunk_id']} | Page {chunk['page']} ---")
    print(chunk["text"])