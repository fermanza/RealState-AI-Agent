from fastapi import FastAPI

from app.api.routes import router

app = FastAPI(
    title="Real Estate AI Agent",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def home():

    return {
        "application": "Real Estate AI Agent",
        "version": "1.0.0",
        "status": "running"
    }