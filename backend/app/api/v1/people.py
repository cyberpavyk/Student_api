from fastapi import APIRouter, HTTPException

from ...db.database import SessionDep
from ..schemas.models import StudentRead, StudentCreate
from ...service import people as people_service
from ...db.models import Student, Professor

router = APIRouter()


@router.post("/student", response_model=StudentRead)
async def create_student(student: StudentCreate, session: SessionDep):
    res = await people_service.create_student(student, session)
    if type(res) not in (Student, Professor):
        raise HTTPException(status_code=400, detail=res)
    return res


@router.get("/student/{id}", response_model=StudentRead)
async def get_student(id: int, session: SessionDep):
    res = await people_service.get_student(id, session)
    if isinstance(res, dict) and "error" in res:
        raise HTTPException(status_code=404, detail=res)
    return res
