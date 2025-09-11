from fastapi import FastAPI
from routers.students import router as students_router
from routers.marks import router as marks_router
from auth import auth_middleware
from schema import schema
from starlette_graphene3 import GraphQLApp, make_playground_handler

app = FastAPI()

app.include_router(students_router, prefix="/students")
app.include_router(marks_router, prefix="/marks")

# app.middleware("http")(auth_middleware)

app.add_route("/graphql", GraphQLApp(schema=schema, on_get=make_playground_handler()))
