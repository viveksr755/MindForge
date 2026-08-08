from app.middleware.logging import LoggingMiddleware
from app.shared.exception_handlers import mindforge_exception_handler
from app.shared.exceptions import MindForgeException
from fastapi import FastAPI
from app.api.v1.router import api_router


def register_middlewares(app: FastAPI) -> None:
    app.add_middleware(LoggingMiddleware)


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(
        MindForgeException,
        mindforge_exception_handler,
    )


def register_routes(app: FastAPI) -> None:
    app.include_router(api_router)


