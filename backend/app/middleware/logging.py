import time

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

from app.core.logging import logger


class LoggingMiddleware(BaseHTTPMiddleware):
    """
    Logs every incoming request and outgoing response.
    """

    async def dispatch(self, request: Request, call_next):
        start_time = time.perf_counter()

        logger.info(
            "Incoming Request | {} {}",
            request.method,
            request.url.path,
        )

        response = await call_next(request)

        process_time = time.perf_counter() - start_time

        response.headers["X-Process-Time"] = f"{process_time:.4f}"

        logger.info(
            "Completed Request | {} {} | {} | {:.4f}s",
            request.method,
            request.url.path,
            response.status_code,
            process_time,
        )

        return response