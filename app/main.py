from fastapi import FastAPI

from app.api.routes.chat import router as chat_router


app = FastAPI(
    title="LLM Inference Platform",
    description="A multi-provider LLM inference gateway",
    version="0.1.0"
)


@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(chat_router)