from fastapi import APIRouter

from app.schemas import HealthCheck

router = APIRouter(tags=["health"])


@router.get("/health", response_model=HealthCheck)
def health_check():
    return {"status": "ok"}
