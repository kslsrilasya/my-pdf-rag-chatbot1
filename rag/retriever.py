from rag.embeddings import generate_embeddings
from rag.vector_store import collection


def retrieve_chunks(question, top_k=3):
    """Find the most relevant PDF chunks for a question."""

    # Convert the question into an embedding
    question_embedding = generate_embeddings([question])[0]

    # Search ChromaDB for similar chunks
    results = collection.query(
        query_embeddings=[question_embedding.tolist()],
        n_results=top_k
    )

    retrieved_chunks = []

    for text, metadata, distance in zip(
        results["documents"][0],
        results["metadatas"][0],
        results["distances"][0]
    ):
        retrieved_chunks.append({
            "text": text,
            "page": metadata["page"],
            "chunk_id": metadata["chunk_id"],
            "distance": distance
        })

    return retrieved_chunks