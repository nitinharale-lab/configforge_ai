from fastapi import APIRouter
from app.core.config import settings

router = APIRouter()


@router.get('/health')
def health() -> dict:
    return {"status": "ok", "mode": settings.generation_mode, "offline_mode": settings.offline_mode}
