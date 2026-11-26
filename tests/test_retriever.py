from rag.retriever import retrieve_chunks
from rag.generator import generate_answer

question = "What values are given for the ElGamal Digital Signature Algorithm?"

results = retrieve_chunks(question, top_k=2)

print("Question:", question)
print(f"\nRetrieved {len(results)} chunks")

for result in results:
    print(f"\n--- Page {result['page']} | Chunk {result['chunk_id']} ---")
    print(f"Distance: {result['distance']:.4f}")
    print(result["text"])

print("\n--- Gemini Generated Answer ---")

answer = generate_answer(question, results)

print(answer)