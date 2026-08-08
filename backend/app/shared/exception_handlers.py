from fastapi import Request
from fastapi.responses import JSONResponse

from app.core.logging import logger
from app.shared.exceptions import MindForgeException


async def mindforge_exception_handler(
    request: Request,
    exc: MindForgeException,
) -> JSONResponse:
    logger.error(
        "{} {} -> {} ({})",
        request.method,
        request.url.path,
        exc.message,
        exc.status_code,
    )

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "message": exc.message,
        },
    )