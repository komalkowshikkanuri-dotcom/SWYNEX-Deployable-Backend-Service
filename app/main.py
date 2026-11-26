
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.responses import JSONResponse

from app.database import Base, engine
from app.routers import tasks, users

# Import models so SQLAlchemy knows about all tables.
from app import models  # noqa: F401


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create database tables when the application starts.
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(
    title="SWYNEX Deployable Backend Service",
    description="A JWT-authenticated task management API.",
    version="1.0.0",
    lifespan=lifespan,
)


app.include_router(users.router)
app.include_router(tasks.router)


@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "healthy"}


@app.exception_handler(404)
async def not_found_handler(request, exc):
    return JSONResponse(
        status_code=404,
        content={"detail": "Resource not found"},
    )

