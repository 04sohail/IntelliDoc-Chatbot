from fastapi import APIRouter, Depends
from app.schemas.chat_schema import ChatRequest, ChatResponse
from app.middleware.auth_dependency import get_current_user
from app.services.langchain_service import process_chat

router = APIRouter(prefix="/chat", tags=["Chat"])

@router.post("/", response_model=ChatResponse)
async def ask_question(request: ChatRequest, current_user = Depends(get_current_user)):
    return await process_chat(request, current_user)

@router.get("/history/{document_id}")
def get_chat_history(document_id: str, current_user = Depends(get_current_user)):
    # Return list of question-answer pairs for that document
    ...
