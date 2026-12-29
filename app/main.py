
from fastapi import FastAPI
from pydantic import BaseModel

from app.services.chat_service import create_chat_completion

app = FastAPI()


class ChatRequest(BaseModel):
    message: str
    model: str = "demo-model"


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.post("/v1/chat/completions")
def chat_completions(request: ChatRequest):
    result = create_chat_completion(
        message=request.message,
        model=request.model
    )

    return result
