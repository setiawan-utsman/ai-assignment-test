from fastapi import APIRouter, UploadFile
import os, shutil
from services.document_service import process_document

router = APIRouter()

@router.post("/documents")
async def upload_file(file: UploadFile):
    os.makedirs("uploads", exist_ok=True)

    save_path = f"uploads/{file.filename}"
    with open(save_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    return process_document(save_path)
