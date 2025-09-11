from peewee import SqliteDatabase, Model, CharField, DateField, ForeignKeyField, IntegerField


db = SqliteDatabase("database.db")


class Student(Model):
    first_name = CharField()
    last_name = CharField()
    birthday = DateField()

    class Meta:
        database = db


class Mark(Model):
    student = ForeignKeyField(Student, backref="marks")
    subject = CharField()
    value = IntegerField()

    class Meta:
        database = db


if __name__ == "__main__":
    # db.create_tables([Mark])

    import random
    for student in Student.select():
        for i in range(5):
            Mark.create(student=student, subject="Programming", value=random.randint(0, 100))
    