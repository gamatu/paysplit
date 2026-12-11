from fastapi import FastAPI

from app.core.database import Base, engine
from app.models import User
from app.routes.auth import router as auth_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="PaySplit API",
    description="Backend API for automated salary splitting",
    version="0.1.0"
)

app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to PaySplit API",
        "status": "running",
        "version": "0.1.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "PaySplit"
    }




