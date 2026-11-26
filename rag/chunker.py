def chunk_text(pages, chunk_size=500, overlap=100):
    """Split extracted page text into smaller overlapping chunks."""

    chunks = []
    chunk_id = 0

    for page in pages:
        text = page["text"]
        page_number = page["page"]

        start = 0

        while start < len(text):
            end = start + chunk_size
            chunk = text[start:end].strip()

            if chunk:
                chunks.append({
                    "chunk_id": chunk_id,
                    "page": page_number,
                    "text": chunk
                })
                chunk_id += 1

            if end >= len(text):
                break

            start += chunk_size - overlap

    return chunks