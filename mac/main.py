"""
Aplicação FastAPI - API de Carros
"""
from fastapi import FastAPI
from starlette.middleware.cors import CORSMiddleware

from mac.core.config import get_settings
from mac.core.logging import setup_logging
from mac.api.v1.router import router as api_router

# Configuração
settings = get_settings()

# Configurar logging
setup_logging()


def create_application() -> FastAPI:
    """
    Cria e configura a aplicação FastAPI.

    Returns:
        FastAPI: Instância configurada da aplicação
    """
    application = FastAPI(
        title=settings.APP_NAME,
        description="API RESTful para gerenciamento de carros",
        version=settings.APP_VERSION,
        root_path=settings.FASTAPI_ROOT_PATH,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    # CORS Middleware
    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=settings.CORS_CREDENTIALS,
        allow_methods=settings.CORS_METHODS,
        allow_headers=settings.CORS_HEADERS,
    )

    # Incluir rotas
    application.include_router(api_router, prefix="/api/v1")

    return application


# Instância da aplicação
app = create_application()


@app.get("/", tags=["Health"])
def root():
    """
    Endpoint raiz - Health check
    """
    return {
        "status": "ok",
        "message": "API de Carros está rodando",
        "version": settings.APP_VERSION
    }


@app.get("/health", tags=["Health"])
def health_check():
    """
    Endpoint de health check
    """
    return {"status": "healthy"}
