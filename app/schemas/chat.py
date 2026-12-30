from pydantic import BaseModel, Field, ConfigDict


class ChatRequest(BaseModel):

    model_config = ConfigDict(extra="forbid")

    message: str = Field(
        min_length=1,
        max_length=8192,
        description="User message sent to the model"
    )

    model: str = Field(
        default="demo-model",
        min_length=1,
        description="Model identifier"
    )

class ChatResponse(BaseModel):

    model: str
    input: str
    response: str
    status: str


class ErrorDetail(BaseModel):
    code: str
    message: str


class ErrorResponse(BaseModel):
    error: ErrorDetail