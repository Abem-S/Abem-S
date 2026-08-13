from fastapi import APIRouter
from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str = "ok"


router = APIRouter()


@router.get("/healthz", response_model=HealthResponse)
async def get_health() -> HealthResponse:
    return HealthResponse(status="ok")
