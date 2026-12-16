from fastapi import APIRouter, HTTPException, status, Response

from models.student_model import StudentCreate, Student
from controllers import student_controller

router = APIRouter(
    prefix="/students",
    tags=["Students"]
)


# 1. Create Student
@router.post("/", response_model=Student,
             status_code=status.HTTP_201_CREATED)
def create_student(student: StudentCreate):
    return student_controller.create_student(student)


# 2. Read All Students
@router.get("/", response_model=list[Student])
def get_all_students():
    return student_controller.get_all_students()


# 3. Read Student By ID
@router.get("/{student_id}", response_model=Student)
def get_student(student_id: int):
    student = student_controller.get_student_by_id(student_id)

    if student is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# 4. Update Student
@router.put("/{student_id}", response_model=Student)
def update_student(student_id: int, student: StudentCreate):
    updated = student_controller.update_student(
        student_id, student
    )

    if updated is None:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return updated


# 5. Delete Student
@router.delete("/{student_id}", status_code=204)
def delete_student(student_id: int):
    deleted = student_controller.delete_student(student_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return Response(status_code=204)