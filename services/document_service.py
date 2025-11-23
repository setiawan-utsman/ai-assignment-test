import os
from extractor.extract_pdf import extract_text_from_pdf
from extractor.extract_docx import extract_text_from_docx
from extractor.extract_csv import extract_text_from_csv
from extractor.chunker import chunk_text
from services.embedding_service import embed_and_store

def process_document(file_path: str):
    ext = os.path.splitext(file_path)[1].lower()

    if ext == ".pdf":
        text = extract_text_from_pdf(file_path)
    elif ext == ".docx":
        text = extract_text_from_docx(file_path)
    elif ext == ".csv":
        text = extract_text_from_csv(file_path)
    else:
        raise ValueError("Unsupported file type")

    chunks = chunk_text(text)
    embed_and_store(chunks)

    return {"chunks": len(chunks), "status": "stored"}
