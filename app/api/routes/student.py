from typing import List

from fastapi import APIRouter
from app.schemas.student_schema import (
    Student,
    StudentResponse
)

from app.services.student_service import (
    calculate_percentage,
    save_student,
    get_all_students
)

router = APIRouter()


@router.post(
    "/students",
    response_model=StudentResponse
)
async def create_student(student: Student):

    percentage = calculate_percentage(student.marks)

    student_data = {
        "id": student.id,
        "name": student.name,
        "marks": student.marks,
        "percentage": percentage
    }

    saved_student = save_student(student_data)

    return saved_student


@router.get(
    "/students",
    response_model=List[StudentResponse]
)
async def read_students():

    students = get_all_students()

    return students