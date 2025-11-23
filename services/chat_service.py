import requests
from core.chroma_client import chroma_collection
from embedder.embedder import get_embedding
from core.config import LLM_API_KEY, LLM_BASE_URL, LLM_MODEL

# def query_chroma(query: str, top_k=3):
#     query_vec = get_embedding(query)

#     result = chroma_collection.query(
#         query_embeddings=[query_vec],
#         n_results=top_k
#     )
    
#     # print(result["metadatas"][0])
#     return result["metadatas"][0]

def query_chroma(query: str, top_k: int = 3):
    query_vec = get_embedding(query)

    result = chroma_collection.query(
        query_embeddings=[query_vec],
        n_results=top_k
    )

    docs = result["documents"][0]   # documents sudah STRING

    # Print debug
    print("==================== RAW DOCUMENTS FROM CHROMA ====================")
    for idx, d in enumerate(docs):
        print(f"DOC {idx} TYPE:", type(d))
        print(f"DOC {idx} CONTENT:", d[:200] if isinstance(d, str) else d)
    print("===================================================================")

    return docs



def chat_with_llm(query: str):
    docs = query_chroma(query)

    context = "\n\n".join(docs) if docs else "TIDAK ADA DATA."

    payload = {
        "model": LLM_MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "Anda adalah AI Assistant berbasis RAG.\n"
                    "Aturan WAJIB diikuti:\n"
                    "1. Anda HANYA boleh menjawab berdasarkan KONTEKS.\n"
                    "2. Jika jawaban tidak ada dalam konteks, jawab: "
                    "\"Saya tidak menemukan jawaban di dokumen.\"\n"
                    "3. DILARANG menggunakan pengetahuan di luar konteks.\n"
                    "4. DILARANG membuat asumsi.\n"
                    "5. Jawaban harus akurat sesuai teks dokumen."
                )
            },
            {
                "role": "system",
                "content": f"--- KONTEKS DOKUMEN ---\n{context}\n------------------------"
            },
            {
                "role": "user",
                "content": query
            }
        ]
    }

    headers = {
        "Authorization": f"Bearer {LLM_API_KEY}",
        "Content-Type": "application/json"
    }

    r = requests.post(f"{LLM_BASE_URL}/chat/completions", json=payload, headers=headers)
    r.raise_for_status()

    return r.json()["choices"][0]["message"]["content"]


