from fastapi import APIRouter
from pydantic import BaseModel
from db import Mark

from typing import List

router = APIRouter()


class MarkCreateModel(BaseModel):
    subject: str
    value: int
    student_id: int



class MarkModel(MarkCreateModel):
    id: int


@router.get("")
def get_marks(student_id: int | None = None) -> List[MarkModel]:
    marks = Mark.select()

    if student_id:
        marks = marks.where(Mark.student_id == student_id)

    return [
        MarkModel(id=mark.id, subject=mark.subject, value=mark.value, student_id=mark.student_id) 
        for mark in marks
    ]


@router.post("")
def create_mark(mark_create_model: MarkCreateModel) -> MarkModel:
    mark = Mark.create(subject=mark_create_model.subject, value=mark_create_model.value, student_id=mark_create_model.student_id)
    return MarkModel(id=mark.id, subject=mark.subject, value=mark.value, student_id=mark.student_id)