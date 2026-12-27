from fastapi import  FastAPI
from pydantic import  BaseModel
from uuid import  uuid4
from fastapi.middleware.cors import CORSMiddleware
# npm start
# uvicorn main:app --port  8000 --reload


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
)



# @app.get('/')
# def read_base_page():
#     return {"message": "hello world"}


class TaskSchema(BaseModel):
    id: str
    title:str
    completed: bool


class TaskCreateSchema(BaseModel):
    title: str

tasks: list[TaskSchema] = []

@app.get('/tasks')
def read_tasks() -> list[TaskSchema]:
    return tasks


@app.post('/tasks')
def create_task(payload: TaskCreateSchema) -> TaskSchema:
    new_task = TaskSchema(id=str(uuid4()), title=payload.title, completed=False)
    tasks.append(new_task)
    return new_task
