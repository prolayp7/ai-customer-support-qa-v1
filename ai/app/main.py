import logging

from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.core.config import settings
from app.core.logging import setup_logging
from app.core.exceptions import AppException
from app.core.exception_handlers import (
    app_exception_handler,
    generic_exception_handler
)


setup_logging()

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Starting AI Customer Support QA application")

    yield

    logger.info("Shutting down AI Customer Support QA application")


app = FastAPI(
    title=settings.APP_NAME,
    description="AI-powered Customer Support Quality and Compliance Platform",
    version=settings.APP_VERSION,
    debug=settings.DEBUG,
    lifespan=lifespan
)

app.add_exception_handler(
    AppException,
    app_exception_handler
)

app.add_exception_handler(
    Exception,
    generic_exception_handler
)


@app.get("/")
async def root():

    logger.info("Root endpoint accessed")

    return {
        "message": settings.APP_NAME,
        "environment": settings.APP_ENV,
        "status": "running"
    }


@app.get("/health")
async def health_check():

    logger.info("Health check requested")

    return {
        "status": "healthy"
    }


@app.get("/test-error")
async def test_error():

    raise AppException(
        message="Test application exception",
        status_code=400
    )