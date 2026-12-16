from pydantic import BaseModel, Field

class StudentCreate(BaseModel):
    name: str = Field(..., min_length=2)
    email: str = Field(..., pattern=r"^[\w.-]+@[\w.-]+\.\w+$")
    course: str = Field(..., min_length=2)
    semester: int = Field(..., ge=1, le=8)

class Student(StudentCreate):
    id: int