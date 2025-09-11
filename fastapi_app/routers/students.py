from fastapi import APIRouter, Response, HTTPException
from db import Student, Mark
from pydantic import BaseModel, Field, field_validator, computed_field
from datetime import date, timedelta
from routers.marks import MarkModel
from typing import Optional, List

router = APIRouter()

def validate_birthday_logic(birthday: date, field_name: str = "birthday") -> date:
    """Centralized birthday validation logic"""
    today = date.today()
    
    # Check if birthday is not in the future
    if birthday > today:
        raise ValueError(f"{field_name.capitalize()} cannot be in the future")
    
    return birthday

class StudentCreateModel(BaseModel):
    first_name: str = Field(..., min_length=1, max_length=50, description="Student's first name")
    last_name: str = Field(..., min_length=1, max_length=50, description="Student's last name")
    birthday: date = Field(..., description="Student's birthday")

    @field_validator('birthday')
    @classmethod
    def validate_birthday(cls, v: date) -> date:
        return validate_birthday_logic(v)


class StudentPartialUpdateModel(BaseModel):
    first_name: Optional[str] = Field(None, min_length=1, max_length=50, description="Student's first name")
    last_name: Optional[str] = Field(None, min_length=1, max_length=50, description="Student's last name")
    birthday: Optional[date] = Field(None, description="Student's birthday")
    
    @field_validator('birthday')
    @classmethod
    def validate_birthday(cls, v: Optional[date]) -> Optional[date]:
        if v is None:
            return v
        return validate_birthday_logic(v)

class StudentModel(StudentCreateModel):
    id: int

class StudentWithMarksModel(StudentModel):
    marks: List[MarkModel]

    @computed_field
    def average_mark(self) -> float:
        return sum(mark.value for mark in self.marks) / len(self.marks)


@router.get("")
def get_students(q: str | None = None):
    students = Student.select()

    if q:
        students = students.where(Student.first_name.contains(q) | Student.last_name.contains(q))
    
    results = []
    for student in students:
        results.append(StudentModel(id=student.id, first_name=student.first_name, last_name=student.last_name, birthday=student.birthday))
    
    return results


@router.get("/birthday", response_model=List[StudentModel])
def get_students_by_birthday():
    today = date.today()
    students = Student.select().where(Student.birthday.month == today.month, Student.birthday.day == today.day)
    
    results = []
    for student in students:
        results.append(StudentModel(id=student.id, first_name=student.first_name, last_name=student.last_name, birthday=student.birthday))
    
 
    return results


@router.get("/{student_id}", response_model=StudentWithMarksModel)
def get_student(student_id: int):
    try:
        student = Student.select().join(Mark).where(Student.id == student_id).get()
    except Student.DoesNotExist:
        raise HTTPException(status_code=404, detail="Student not found")
    
    return StudentWithMarksModel(
        id=student.id, 
        first_name=student.first_name, 
        last_name=student.last_name, 
        birthday=student.birthday,
        marks=[
            MarkModel(
                id=mark.id,
                subject=mark.subject, 
                value=mark.value,
                student_id=mark.student_id) 
                for mark in student.marks
                ]
        )


@router.post("", response_model=StudentModel, status_code=201)
def create_student(student_create_model: StudentCreateModel):
    student = Student.create(first_name=student_create_model.first_name, last_name=student_create_model.last_name, birthday=student_create_model.birthday)
    return StudentModel(id=student.id, first_name=student.first_name, last_name=student.last_name, birthday=student.birthday)


@router.put("/{student_id}", response_model=StudentModel)
def update_student(student_id: int, student_create_model: StudentCreateModel):
    try:
        student = Student.get(Student.id == student_id)
    except Student.DoesNotExist:
        raise HTTPException(status_code=404, detail="Student not found")
    
    student = Student.update(first_name=student_create_model.first_name, last_name=student_create_model.last_name, birthday=student_create_model.birthday).where(Student.id == student_id).execute()
    return StudentModel(id=student.id, first_name=student.first_name, last_name=student.last_name, birthday=student.birthday)


@router.patch("/{student_id}", response_model=StudentModel)
def patch_student(student_id: int, student_create_model: StudentPartialUpdateModel):
    try:
        student = Student.get(Student.id == student_id)
    except Student.DoesNotExist:
        raise HTTPException(status_code=404, detail="Student not found")
    
    update_data = student_create_model.model_dump(exclude_unset=True)
    Student.update(**update_data).where(Student.id == student_id).execute()
    student = Student.get(Student.id == student_id)
    return StudentModel(id=student.id, first_name=student.first_name, last_name=student.last_name, birthday=student.birthday)


@router.delete("/{student_id}", status_code=204)
def delete_student(student_id: int):
    try:
        student = Student.get(Student.id == student_id)
    except Student.DoesNotExist:
        raise HTTPException(status_code=404, detail="Student not found")
    
    Student.delete().where(Student.id == student_id).execute()
    return Response(status_code=204)
