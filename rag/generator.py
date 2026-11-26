import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_answer(question, retrieved_chunks):
    """Generate an answer using Gemini and retrieved PDF context."""

    # Combine retrieved chunks into one context
    context = "\n\n".join(
        chunk["text"] for chunk in retrieved_chunks
    )

    # Create the prompt
    prompt = f"""
    You are a helpful PDF question-answering assistant.

    Answer the user's question using ONLY the context provided below.
    If the answer is not available in the context, say that
    the information was not found in the uploaded PDF.

    CONTEXT:
    {context}

    QUESTION:
    {question}

    ANSWER:
    """

    # Send prompt to Gemini
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text