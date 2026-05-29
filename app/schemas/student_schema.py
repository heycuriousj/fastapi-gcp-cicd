from pydantic import BaseModel, Field


class Student(BaseModel):
    id: int
    name: str
    marks: int = Field(..., ge=0, le=500)


class StudentResponse(BaseModel):
    id: int
    name: str
    marks: int
    percentage: float