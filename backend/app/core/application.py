from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.v1.router import api_router
from app.middleware.logging import LoggingMiddleware
from app.shared.exception_handlers import mindforge_exception_handler
from app.shared.exceptions import MindForgeException


def register_middlewares(app: FastAPI) -> None:
    app.add_middleware(LoggingMiddleware)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=[
            "http://localhost:5173",
            "http://127.0.0.1:5173",
        ],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )


def register_exception_handlers(app: FastAPI) -> None:
    app.add_exception_handler(
        MindForgeException,
        mindforge_exception_handler,
    )


def register_routes(app: FastAPI) -> None:
    app.include_router(api_router)