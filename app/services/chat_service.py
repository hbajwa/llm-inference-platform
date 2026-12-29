
def create_chat_completion(message: str, model: str) -> dict:
    """
    Generate a simulated chat completion.

    This is business logic and should not depend
    on FastAPI or HTTP request objects.
    """

    response = f"Echo: {message}"

    return {
        "model": model,
        "input": message,
        "response": response,
        "status": "success"
    }
