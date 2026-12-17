from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

students = {}

class Student(BaseModel):
    name: str
    age: int
    course: str

# CREATE
@app.post("/students/")
def create_student(student: Student):
    student_id = len(students) + 1
    students[student_id] = student
    return {"id": student_id, "student": student}

# READ
@app.get("/students/")
def get_students():
    return students

# READ ONE
@app.get("/students/{student_id}")
def get_student(student_id: int):
    if student_id not in students:
        raise HTTPException(404, "Student not found")
    return students[student_id]

# UPDATE
@app.put("/students/{student_id}")
def update_student(student_id: int, student: Student):
    if student_id not in students:
        raise HTTPException(404, "Student not found")
    students[student_id] = student
    return student

# DELETE
@app.delete("/students/{student_id}")
def delete_student(student_id: int):
    if student_id not in students:
        raise HTTPException(404, "Student not found")
    del students[student_id]
    return {"message": "Student deleted"}