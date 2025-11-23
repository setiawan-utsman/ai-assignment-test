from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routers.upload_router import router as upload_router
from routers.chat_router import router as chat_router

app = FastAPI(
    title="Document Extraction API",
    description="Upload → Extract → Chunk service for AI Agent",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register routers
# app.include_router(document_router, prefix="/documents", tags=["Document Service"])
# app.include_router(embed_router, prefix="/embed", tags=["Embedding"])
app.include_router(upload_router, prefix="/api/v1/upload", tags=["Upload"])
app.include_router(chat_router, prefix="/api")
