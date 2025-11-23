from core.config import CHUNK_SIZE

def chunk_text(text: str, size: int = CHUNK_SIZE):
    chunks = [text[i:i+size] for i in range(0, len(text), size)]
    print("Generated chunks:", len(chunks))
    return chunks
