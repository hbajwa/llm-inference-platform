
from opentelemetry import trace

tracer = trace.get_tracer(__name__)


def create_chat_completion(message: str, model: str) -> dict:
    """
    Generate a simulated chat completion.

    This is business logic and should not depend
    on FastAPI or HTTP request objects.
    """

    with tracer.start_as_current_span("chat.create_completion") as span:
        span.set_attribute("llm.model", model)
        span.set_attribute("llm.operation", "chat_completion")

        response = f"Echo: {message}"

        return {
            "model": model,
            "input": message,
            "response": response,
            "status": "success"
        }
