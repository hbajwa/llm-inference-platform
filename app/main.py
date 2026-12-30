from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException

from app.api.routes.chat import router as chat_router
from app.api.exception_handlers import (
    validation_exception_handler,
    http_exception_handler,
    generic_exception_handler
)

app = FastAPI(
    title="LLM Inference Platform",
    description="A multi-provider LLM inference gateway",
    version="0.1.0"
)

app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler
)

app.add_exception_handler(
    HTTPException,
    http_exception_handler
)

app.add_exception_handler(
    Exception,
    generic_exception_handler
)

@app.get("/health")
def health_check():
    return {"status": "healthy"}

app.include_router(chat_router)