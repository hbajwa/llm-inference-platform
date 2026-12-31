from app.monitoring.logging_config import configure_logging
from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException
from opentelemetry.sdk.resources import Resource
from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import (
    SimpleSpanProcessor,
    ConsoleSpanExporter,
)
from opentelemetry.instrumentation.fastapi import FastAPIInstrumentor

from app.api.routes.chat import router as chat_router
from app.api.exception_handlers import (
    validation_exception_handler,
    http_exception_handler,
    generic_exception_handler,
)

resource = Resource.create({
    "service.name": "llm-inference-gateway",
    "service.version": "0.1.0",
    "deployment.environment": "development"
})


# Configure OpenTelemetry
tracer_provider = TracerProvider(resource=resource)

tracer_provider.add_span_processor(
    SimpleSpanProcessor(ConsoleSpanExporter())
)

trace.set_tracer_provider(tracer_provider)

configure_logging()


# Create FastAPI application
app = FastAPI(
    title="LLM Inference Platform",
    description="A multi-provider LLM inference gateway",
    version="0.1.0",
)

# Register exception handlers
app.add_exception_handler(
    RequestValidationError,
    validation_exception_handler,
)

app.add_exception_handler(
    HTTPException,
    http_exception_handler,
)

app.add_exception_handler(
    Exception,
    generic_exception_handler,
)

# Register endpoints
@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(chat_router)

# Enable automatic HTTP tracing
FastAPIInstrumentor.instrument_app(app)
