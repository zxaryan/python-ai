
from fastapi import FastAPI

app = FastAPI(
    title="Todo API",
    description="Todo application using FastAPI",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Todo API is running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "UP"
    }
