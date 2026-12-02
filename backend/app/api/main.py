from fastapi import FastAPI
from contextlib import asynccontextmanager
from ..db.database import init_db

from .v1.people import router as people_router
from .exceptions.base import register_exception_handlers


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(people_router, prefix="/v1/people", tags=["People"])
register_exception_handlers(app)


@app.get("/")
async def read_root():
    return {"message": "Go to '/docs' to explore opportunities"}
