"""Demo project — FastAPI service for pipeline validation."""
import time

from fastapi import FastAPI

app = FastAPI(title="Demo Project", version="0.1.0")

_start_time = time.monotonic()


@app.get("/health")
async def health():
    uptime_seconds = round(time.monotonic() - _start_time, 2)
    return {"status": "healthy", "uptime_seconds": uptime_seconds}


@app.get("/")
async def root():
    return {"message": "Demo project is running"}
