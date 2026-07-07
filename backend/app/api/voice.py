from fastapi import APIRouter

from app.core.container import container

router = APIRouter()


@router.post("/voice")
def voice_command(command: str | None = None, session_id: str | None = None):
    try:
        result = container.voice_service.handle_command(
            command or "",
            service=container.cooking_service,
            session_id=session_id,
        )
        return result
    except Exception as exc:
        return {
            "status": "error",
            "message": "Voice command failed.",
            "data": {"error": str(exc)},
        }