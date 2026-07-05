from fastapi import APIRouter

from app.core.container import container

from fastapi import APIRouter

from app.core.container import container

router = APIRouter()


@router.post("/voice")
def voice_command(command: str):
    result = container.voice_service.handle_command(
        command,
        service=container.cooking_service  
    )

    return result