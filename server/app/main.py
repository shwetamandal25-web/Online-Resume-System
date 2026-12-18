from fastapi import FastAPI

from app.core.database import Base, engine
from app.models import User, Resume

from app.routers import auth
from app.routers import users
from app.routers import resumes


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="Online Resume System API",
    description="Backend API for Online Resume System",
    version="1.0.0"
)


app.include_router(auth.router)
app.include_router(users.router)
app.include_router(resumes.router)


@app.get("/")
def root():
    return {
        "message": "Online Resume System API is running"
    }