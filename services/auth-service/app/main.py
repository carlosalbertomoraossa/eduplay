"""
auth-service — EduPlay
Spec: /specs/domains/auth/spec.md
API contract: /specs/apis/auth-service.openapi.yaml
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import auth_router, children_router

app = FastAPI(
    title="EduPlay Auth Service",
    version="1.0.0",
    docs_url="/docs",
    openapi_url="/openapi.json",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Restringir en producción
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router, prefix="/v1/auth", tags=["auth"])
app.include_router(children_router, prefix="/v1/auth/children", tags=["children"])


@app.get("/health")
async def health():
    return {"status": "ok", "service": "auth-service"}
