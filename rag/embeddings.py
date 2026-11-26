from sentence_transformers import SentenceTransformer


model = SentenceTransformer("all-MiniLM-L6-v2")


def generate_embeddings(texts):
    """Convert a list of texts into numerical embeddings."""

    embeddings = model.encode(texts)

    return embeddings