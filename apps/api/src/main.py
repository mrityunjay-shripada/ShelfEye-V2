"""ShelfEye V2 – FastAPI application entrypoint."""

from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import ORJSONResponse

from src.core.config import get_settings
from src.core.logging import setup_logging, get_logger
from src.presentation.api.v1.router import api_router

settings = get_settings()
logger = get_logger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup / shutdown lifecycle."""
    setup_logging(settings.log_level)
    logger.info(
        "starting_shelfeye",
        app_name=settings.app_name,
        env=settings.app_env,
        debug=settings.debug,
    )
    # Future: warm caches, connect to vector store, load prompt registry, etc.
    yield
    logger.info("shutting_down_shelfeye")


app = FastAPI(
    title="ShelfEye V2 API",
    description=(
        "Enterprise Retail Intelligence Platform – "
        "Deterministic Sales Intelligence + Responsible Generative AI"
    ),
    version="0.1.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
    default_response_class=ORJSONResponse,
    lifespan=lifespan,
)

# CORS – tighten in production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount versioned API
app.include_router(api_router, prefix=settings.api_v1_prefix)


@app.get("/health", tags=["Platform"])
async def health():
    """Liveness probe."""
    return {
        "status": "ok",
        "service": settings.app_name,
        "version": "0.1.0",
        "env": settings.app_env,
    }


@app.get("/ready", tags=["Platform"])
async def ready():
    """Readiness probe – extend with DB / OpenSearch checks later."""
    return {"status": "ready"}
