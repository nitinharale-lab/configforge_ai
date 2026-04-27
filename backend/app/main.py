from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes_health import router as health_router
from app.api.routes_generate import router as generate_router
from app.api.routes_evaluate import router as evaluate_router
from app.core.logging import setup_logging

setup_logging()
app = FastAPI(title='ConfigForge AI')
app.add_middleware(CORSMiddleware, allow_origins=['*'], allow_credentials=True, allow_methods=['*'], allow_headers=['*'])
app.include_router(health_router)
app.include_router(generate_router)
app.include_router(evaluate_router)
