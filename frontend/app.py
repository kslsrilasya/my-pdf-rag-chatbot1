
import sys
from pathlib import Path

# Add the project root to Python's import path
PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(PROJECT_ROOT))

import streamlit as st

from rag.pdf_processor import extract_text_from_pdf
from rag.chunker import chunk_text
from rag.embeddings import generate_embeddings
from rag.vector_store import store_chunks, clear_collection

from rag.retriever import retrieve_chunks
from rag.generator import generate_answer


st.set_page_config(
    page_title="PDF RAG Chatbot",
    page_icon="📚",
    layout="wide"
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "processed_file" not in st.session_state:
    st.session_state.processed_file = None

if "pdf_ready" not in st.session_state:
    st.session_state.pdf_ready = False

if "pdf_stats" not in st.session_state:
    st.session_state.pdf_stats = {}


# Sidebar
with st.sidebar:
    st.title("📚 PDF RAG Chatbot")
    st.write("Upload a PDF and ask questions about its content.")

    uploaded_file = st.file_uploader(
        "Upload your PDF",
        type=["pdf"]
    )

    st.divider()

    if uploaded_file:
        st.success(f"Uploaded: {uploaded_file.name}")

        # Identify the uploaded file
        file_id = f"{uploaded_file.name}_{uploaded_file.size}"

        # Process only if it is a new upload
        if st.session_state.processed_file != file_id:

            # Save uploaded PDF locally
            upload_folder = Path("data/uploads")
            upload_folder.mkdir(parents=True, exist_ok=True)

            pdf_path = upload_folder / uploaded_file.name
            pdf_path.write_bytes(uploaded_file.getvalue())

            # Process PDF
            with st.spinner("Processing your PDF..."):
                pages = extract_text_from_pdf(pdf_path)
                chunks = chunk_text(pages)

                if chunks:
                    embeddings = generate_embeddings(
                        [chunk["text"] for chunk in chunks]
                    )

                    clear_collection()
                    total_chunks = store_chunks(chunks, embeddings)

                    st.session_state.processed_file = file_id
                    st.session_state.pdf_ready = True

                    st.session_state.pdf_stats = {
                        "pages": len(pages),
                        "chunks": len(chunks),
                        "stored": total_chunks
                    }

                    # Reset chat when a new PDF is uploaded
                    st.session_state.messages = []

                else:
                    st.session_state.pdf_ready = False
                    st.error("No readable text found in this PDF.")

        # Show processing statistics
        if st.session_state.pdf_ready:
            st.success("PDF processed successfully!")

            st.write(
                f"Pages extracted: "
                f"{st.session_state.pdf_stats['pages']}"
            )

            st.write(
                f"Chunks created: "
                f"{st.session_state.pdf_stats['chunks']}"
            )

            st.write(
                f"Chunks stored: "
                f"{st.session_state.pdf_stats['stored']}"
            )

    # Clear chat
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []


# Main page
st.title("💬 Chat with your PDF")

st.caption("Ask questions and get answers grounded in your document.")

st.divider()


# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])


# Chat input
question = st.chat_input("Ask something about your PDF...")

if question:

    # Add user question to chat history
    st.session_state.messages.append(
        {"role": "user", "content": question}
    )

    with st.chat_message("user"):
        st.write(question)

    # assistant response
    with st.chat_message("assistant"):
        if not st.session_state.pdf_ready:
            answer = "Please upload and process a PDF first."
            st.warning(answer)

        else:
            try:
                with st.spinner("Searching your PDF and generating answer..."):

                    # Step 1: Retrieve relevant chunks
                    retrieved_chunks = retrieve_chunks(question, top_k=3)

                    # Step 2: Generate answer using Gemini
                    answer = generate_answer(question, retrieved_chunks)

                st.markdown(answer)

            except Exception as e:
                answer = f"Something went wrong: {e}"
                st.error(answer)

    # Save assistant response to chat history
    st.session_state.messages.append(
        {"role": "assistant", "content": answer}
    )
