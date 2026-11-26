from rag.chunker import chunk_text

sample_pages = [
    {
        "page": 1,
        "text": (
            "Retrieval Augmented Generation combines information retrieval "
            "with language generation. A retriever searches for relevant "
            "information from a knowledge source. The retrieved information "
            "is then passed to a language model, which uses it to answer "
            "the user's question. "
        ) * 8
    }
]

chunks = chunk_text(sample_pages)

print("Total chunks:", len(chunks))

for chunk in chunks:
    print(f"\n--- Chunk {chunk['chunk_id']} | Page {chunk['page']} ---")
    print(chunk["text"])