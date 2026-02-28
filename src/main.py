"""Demo project — FastAPI service for pipeline validation."""
import sys

import fastapi
from fastapi import FastAPI

app = FastAPI(title="Demo Project", version="0.1.0")


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/version")
async def version():
    return {
        "api_version": "2.0.0",
        "python_version": sys.version.split()[0],
        "framework": "fastapi",
    }


@app.get("/")
async def root():
    return {"message": "Demo project is running"}
