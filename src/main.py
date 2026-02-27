"""Demo project — FastAPI service for pipeline validation."""
from fastapi import FastAPI

app = FastAPI(title="Demo Project", version="0.1.0")


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/")
async def root():
    return {"message": "Demo project is running"}


@app.get("/greet/{name}")
async def greet(name: str):
    return {"greeting": f"Hello, {name}! Welcome to the demo project."}


@app.get("/goodbye")
async def goodbye():
    return {"message": "Goodbye, see you next time!"}
