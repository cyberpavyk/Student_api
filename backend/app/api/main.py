from fastapi import FastAPI
from contextlib import asynccontextmanager
from ..modules.db.database import init_db

from .v1.professor import router as professor_router
from .v1.student import router as student_router
from .exceptions.base import register_exception_handlers


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(professor_router, prefix="/v1", tags=["Professor"])
app.include_router(student_router, prefix="/v1", tags=["Student"])
register_exception_handlers(app)


@app.get("/")
async def read_root():
    return {"message": "Go to '/docs' to explore opportunities"}
