
from opentelemetry import trace
import logging


tracer = trace.get_tracer(__name__)
logger = logging.getLogger(__name__)


def create_chat_completion(message: str, model: str) -> dict:
    """
    Generate a simulated chat completion.

    This is business logic and should not depend
    on FastAPI or HTTP request objects.
    """

    with tracer.start_as_current_span("chat.create_completion") as span:
        span.set_attribute("llm.model", model)
        span.set_attribute("llm.operation", "chat_completion")

        current_span = trace.get_current_span()
        span_context = current_span.get_span_context()

        trace_id = format(span_context.trace_id, "032x")
        span_id = format(span_context.span_id, "016x")

        logger.info(
        "chat_completion_started",
        extra={
        "event": "chat_completion_started",
        "model": model,
        "operation": "chat_completion",
        "trace_id": trace_id,
        "span_id": span_id
             }
        )
        response = f"Echo: {message}"

        return {
            "model": model,
            "input": message,
            "response": response,
            "status": "success"
        }
