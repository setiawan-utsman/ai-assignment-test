import uuid
from embedder.embedder import get_embedding
from core.chroma_client import chroma_collection

def embed_and_store(chunks: list[str]):
    ids, vectors, metadatas, documents = [], [], [], []

    for chunk in chunks:
        cleaned = chunk.strip()
        if cleaned == "":
            continue

        vec = get_embedding(cleaned)

        ids.append(str(uuid.uuid4()))
        vectors.append(vec)
        metadatas.append({"source": "uploaded"})        # metadata boleh kosong
        documents.append(cleaned)   # <===== MASUKKAN TEKS SEBENARNYA DI SINI

    chroma_collection.add(
        ids=ids,
        embeddings=vectors,
        metadatas=metadatas,
        documents=documents          # <===== WAJIB!
    )
