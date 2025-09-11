import graphene
from db import Student


class StudentNode(graphene.ObjectType):
    id = graphene.Int()
    first_name = graphene.String()
    last_name = graphene.String()
    birthday = graphene.Date()



class Query(graphene.ObjectType):
    students = graphene.List(StudentNode, q=graphene.String())

    def resolve_students(self, info, q: str | None = None):
        students = Student.select()
        if q:
            students = students.where(Student.first_name.contains(q) | Student.last_name.contains(q))
        return [StudentNode(id=student.id, first_name=student.first_name, last_name=student.last_name, birthday=student.birthday) for student in students]

schema = graphene.Schema(query=Query)
