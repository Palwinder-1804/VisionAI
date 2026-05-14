from fastapi import (
    APIRouter,
    HTTPException,
)

from pydantic import BaseModel

from app.ai_assistant.ollama_service import (
    OllamaService
)

router = APIRouter()

ollama_service = OllamaService()

class ChatRequest(BaseModel):
    prompt: str

@router.post("/chat")

async def chat(
    request: ChatRequest
):

    try:

        response = ollama_service.analyze_scene(
            request.prompt
        )

    except Exception as exc:

        raise HTTPException(
            status_code=503,
            detail=(
                "AI assistant unavailable. "
                "Ensure Ollama is running and the model is pulled. "
                f"Details: {str(exc)}"
            ),
        ) from exc

    return {
        "response": response
    }