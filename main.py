from fastapi import FastAPI
from routes.student_routes import router

app = FastAPI(
    title="University Student Management API",
    description="FastAPI Student CRUD Application",
    version="1.0"
)

app.include_router(router)


@app.get("/")
def home():
    return {"message": "Student API is running"}