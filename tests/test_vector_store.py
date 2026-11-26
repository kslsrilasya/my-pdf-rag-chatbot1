from pathlib import Path

from rag.pdf_processor import extract_text_from_pdf
from rag.chunker import chunk_text
from rag.embeddings import generate_embeddings
from rag.vector_store import store_chunks

# Read PDF
pdf_path = Path("data/uploads/HOME ASSIGNMENT 3.pdf")
pages = extract_text_from_pdf(pdf_path)

# Create chunks
chunks = chunk_text(pages)

# Generate embeddings
texts = [chunk["text"] for chunk in chunks]
embeddings = generate_embeddings(texts)

# Store everything in ChromaDB
total_stored = store_chunks(chunks, embeddings)

print("Chunks processed:", len(chunks))
print("Records in ChromaDB:", total_stored)
print("Successfully stored in vector database!")

def clear_collection():
    """Remove existing chunks from the collection."""
    existing = collection.get()

    if existing["ids"]:
        collection.delete(ids=existing["ids"])