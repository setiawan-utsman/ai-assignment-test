import requests
from core.config import EMBEDDING_API_URL, EMBEDDING_MODEL

def get_embedding(text: str):
    payload = {
        "model": EMBEDDING_MODEL,
        "input": text
    }

    res = requests.post(EMBEDDING_API_URL, json=payload)
    res.raise_for_status()

    data = res.json()
    vec = data["data"][0]["embedding"]

    print("Embedding dimension:", len(vec))  # must be 1024
    return vec
