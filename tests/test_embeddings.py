from pathlib import Path

from rag.pdf_processor import extract_text_from_pdf
from rag.chunker import chunk_text
from rag.embeddings import generate_embeddings

# Load our PDF
pdf_path = Path("data/uploads/HOME ASSIGNMENT 3.pdf")

# Extract text
pages = extract_text_from_pdf(pdf_path)

# Create chunks
chunks = chunk_text(pages)

# Get text from each chunk
texts = [chunk["text"] for chunk in chunks]

# Generate embeddings
embeddings = generate_embeddings(texts)

# Display results
print("Number of chunks:", len(texts))
print("Number of embeddings:", len(embeddings))
print("Embedding dimensions:", embeddings.shape)

print("\nFirst embedding (first 10 numbers):")
print(embeddings[0][:10])