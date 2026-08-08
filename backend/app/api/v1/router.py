from fastapi import APIRouter

from app.api.v1.endpoints.analytics import (
    router as analytics_router,
)
from app.api.v1.endpoints.auth import (
    router as auth_router,
)
from app.api.v1.endpoints.dashboard import (
    router as dashboard_router,
)
from app.api.v1.endpoints.goals import (
    router as goals_router,
)
from app.api.v1.endpoints.health import (
    router as health_router,
)
from app.api.v1.endpoints.study import (
    router as study_router,
)
from app.api.v1.endpoints.subjects import (
    router as subjects_router,
)
from app.api.v1.endpoints.settings import (
    router as settings_router,
)
from app.api.v1.endpoints.reminders import (
    router as reminders_router,
)

api_router = APIRouter(
    prefix="/api/v1",
)


api_router.include_router(
    health_router,
    tags=["Health"],
)

api_router.include_router(
    auth_router,
    prefix="/auth",
    tags=["Authentication"],
)

api_router.include_router(
    study_router,
    prefix="/study",
    tags=["Study"],
)

api_router.include_router(
    subjects_router,
    prefix="/subjects",
    tags=["Subjects"],
)

api_router.include_router(
    goals_router,
    prefix="/goals",
    tags=["Goals"],
)

api_router.include_router(
    dashboard_router,
    prefix="/dashboard",
    tags=["Dashboard"],
)

api_router.include_router(
    analytics_router,
    prefix="/analytics",
    tags=["Analytics"],
)

api_router.include_router(
    settings_router,
    prefix="/settings",
    tags=["Settings"],
)

api_router.include_router(
    reminders_router,
    prefix="/reminders",
    tags=["Reminders"],
)