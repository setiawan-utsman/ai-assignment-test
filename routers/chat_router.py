from fastapi import APIRouter
from services.chat_service import chat_with_llm

router = APIRouter()

@router.get("/chat")
async def chat(query: str):
    answer = chat_with_llm(query)
    return {"answer": answer}
