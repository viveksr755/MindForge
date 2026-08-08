from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.application import register_exception_handlers, register_middlewares, register_routes
from app.core.config import settings
from app.core.logging import configure_logging, logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting {} v{}", settings.app_name, settings.app_version)
    yield
    logger.info("Shutting down {}", settings.app_name)


def create_app() -> FastAPI:
    configure_logging()
    
    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        debug=settings.debug,
        lifespan=lifespan,
    )

    register_middlewares(app)
    register_exception_handlers(app)
    register_routes(app)

    return app


app = create_app()