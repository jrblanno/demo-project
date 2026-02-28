"""Demo project — FastAPI service for pipeline validation."""
from fastapi import FastAPI

app = FastAPI(title="Demo Project", version="1.0.0")


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/status")
async def status():
    return {"status": "healthy", "version": "1.0.0"}


@app.get("/")
async def root():
    return {"message": "Demo project is running"}
