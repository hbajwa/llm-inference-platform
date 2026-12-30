from fastapi import APIRouter
from pydantic import BaseModel
from app.schemas.chat import ChatRequest, ChatResponse


from app.services.chat_service import create_chat_completion


router = APIRouter(
    prefix="/v1",
    tags=["Chat"]
)






@router.post("/chat/completions")
def chat_completions(request: ChatRequest):
    result = create_chat_completion(
        message=request.message,
        model=request.model
    )
    return result