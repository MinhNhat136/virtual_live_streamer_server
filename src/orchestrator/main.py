"""Orchestrator FastAPI application entry point."""

from __future__ import annotations

import asyncio
from contextlib import asynccontextmanager
from typing import AsyncGenerator

from fastapi import FastAPI


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Manage application lifecycle: startup and shutdown."""
    # TODO: Initialize clients (aiohttp session, Ollama, OBS WebSocket)
    yield
    # TODO: Clean up resources (close sessions, cancel tasks)


app = FastAPI(
    title="Live Streamer Orchestrator",
    version="0.1.0",
    lifespan=lifespan,
)


@app.get("/health")
async def health_check() -> dict[str, str]:
    """Liveness probe endpoint."""
    return {"status": "healthy"}


def run() -> None:
    """Entry point for the orchestrator CLI."""
    import uvicorn
    uvicorn.run("orchestrator.main:app", host="0.0.0.0", port=8000, reload=False)


if __name__ == "__main__":
    run()