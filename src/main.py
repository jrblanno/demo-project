"""Demo project — FastAPI service for pipeline validation."""
from fastapi import FastAPI

app = FastAPI(title="Demo Project", version="0.1.0")


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/")
async def root():
    return {"message": "Demo project is running"}
