from fastapi import FastAPI
from contextlib import asynccontextmanager
from ..db.database import init_db

from .v1.people import router as people_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield


app = FastAPI(lifespan=lifespan)

app.include_router(people_router, prefix="/v1/people", tags=["people"])


@app.get("/")
async def read_root():
    return {"message": "Go to '/docs' to explore opportunities"}


# ___________________________________________________________________


# @app.get("/student/{id}", response_model=StudentRead)
# async def get_student(id: int, session: SessionDep):
#     student = await get_student_by_id(session, id)
#     if student is None:
#         raise HTTPException(status_code=404, detail="Student not found")
#     return student


# @app.get("/faculty/{id}")
# async def get_db_entities(id: int):
#     await get_entity_by_id(session, id, entity=entity)
#     return answer


# ___________________________________________________________________


# @app.post("/student", response_model=StudentCreate)
# async def create_student(input: SessionDep):
#     pass


# # ___________________________________________________________________


# @app.delete("/student/{id}")
# async def delete_student():
#     pass


# # ___________________________________________________________________


# @app.patch("/student/{id}")
# async def patch_student():
#     pass
