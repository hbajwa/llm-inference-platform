from fastapi import APIRouter
from pydantic import BaseModel

from app.services.chat_service import create_chat_completion


router = APIRouter(
    prefix="/v1",
    tags=["Chat"]
)


class ChatRequest(BaseModel):
    message: str
    model: str = "demo-model"


@router.post("/chat/completions")
def chat_completions(request: ChatRequest):
    result = create_chat_completion(
        message=request.message,
        model=request.model
    )
    return result