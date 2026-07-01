from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr, Field, field_validator

app = FastAPI()

students_db = [
    {
        "full_name": "Existing Student",
        "email": "existing@gmail.com",
        "age": 22,
        "course": "java",
        "phone": "0123456789",
    }
]


class StudentCreate(BaseModel):
    full_name: str = Field(..., min_length=3)
    email: EmailStr
    age: int
    course: str
    phone: str

    @field_validator("full_name")
    @classmethod
    def full_name_not_blank(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("full_name không được để trống")
        return value


@app.post("/students", status_code=201)
def create_student(student: StudentCreate):
    for existing in students_db:
        if existing["email"] == student.email:
            raise HTTPException(status_code=400, detail="Email đã tồn tại trong hệ thống")

    new_student = student.model_dump()
    students_db.append(new_student)
    return new_student