import os
import chromadb
from core.config import CHROMA_DB_PATH, COLLECTION_NAME

# Ensure folder exists
os.makedirs(CHROMA_DB_PATH, exist_ok=True)

# Create client
client = chromadb.PersistentClient(path=CHROMA_DB_PATH)

# Always load existing collection; avoid re-create dimension mismatch
try:
    chroma_collection = client.get_collection(COLLECTION_NAME)
    print("Loaded existing Chroma collection")
except:
    chroma_collection = client.create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"},
        embedding_function=None  # we provide embedding manually
    )
    print("Created new Chroma collection")
