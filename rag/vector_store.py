import chromadb

client = chromadb.PersistentClient(path="data/chroma_db")

collection = client.get_or_create_collection(
    name="pdf_chunks",
    metadata={"hnsw:space": "cosine"}
)


def store_chunks(chunks, embeddings):
    """Store text chunks, embeddings, and page metadata."""

    collection.upsert(
        ids=[str(chunk["chunk_id"]) for chunk in chunks],
        documents=[chunk["text"] for chunk in chunks],
        metadatas=[
            {
                "page": chunk["page"],
                "chunk_id": chunk["chunk_id"]
            }
            for chunk in chunks
        ],
        embeddings=embeddings.tolist()
    )

    return collection.count()


def clear_collection():
    """Remove all existing chunks from the collection."""

    existing = collection.get()

    if existing["ids"]:
        collection.delete(ids=existing["ids"])