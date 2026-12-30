"""Liveness-only ASGI application for the first technical increment."""

from fastapi import FastAPI

app = FastAPI(
    title="Open Agentic Banking — Agentic Platform",
    version="0.1.0",
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)


@app.get("/health")
def health() -> dict[str, str]:
    """Report process liveness, not dependency or banking readiness."""
    return {"status": "ok"}
