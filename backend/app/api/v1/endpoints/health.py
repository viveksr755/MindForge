from fastapi import APIRouter
from pydantic import BaseModel

from app.core.config import settings

router = APIRouter(
    prefix="/health",
    tags=["Health"],
)


class HealthResponse(BaseModel):
    """
    Response model for the health check endpoint.
    """

    status: str
    application: str
    version: str
    environment: str


@router.get(
    "",
    response_model=HealthResponse,
    summary="Health Check",
    description="Returns the current health status of the application.",
)
async def health_check() -> HealthResponse:
    """
    Health check endpoint.
    """

    return HealthResponse(
        status="healthy",
        application=settings.app_name,
        version=settings.app_version,
        environment=settings.app_env,
    )


from app.shared.exceptions import MindForgeException

@router.get("/error")
async def test_error():
    raise MindForgeException("This is a test exception.")



from app.db.engine import engine

@router.get("/db-info")
async def db_info():
    return {
        "database": str(engine.url),
        "driver": engine.dialect.name,
    }