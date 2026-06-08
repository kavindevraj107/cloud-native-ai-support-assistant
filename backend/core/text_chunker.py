from typing import List, Dict


def chunk_text(
    text: str,
    chunk_size: int = 700,
    overlap: int = 120
) -> List[Dict[str, object]]:
    if not text or not text.strip():
        return []

    clean_text = " ".join(text.split())

    chunks = []
    start = 0
    chunk_id = 1

    while start < len(clean_text):
        end = start + chunk_size
        chunk = clean_text[start:end]

        chunks.append({
            "chunk_id": chunk_id,
            "text": chunk
        })

        chunk_id += 1
        start += chunk_size - overlap

    return chunks
