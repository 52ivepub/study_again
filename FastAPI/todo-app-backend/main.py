from fastapi import  FastAPI
from pydantic import  BaseModel
from uuid import  uuid4
# uvicorn main:app --port  8000 --reload

app = FastAPI()

tasks: list[TaskSchema] = []

# @app.get('/')
# def read_base_page():
#     return {"message": "hello world"}


class TaskSchema(BaseModel):
    id: str
    title:str
    completed: bool

class TaskCreateSchema(BaseModel):
    title: str


@app.get('/tasks')
def read_tasks():
    return tasks


@app.post('/tasks')
def create_task(payload):
    new_task = TaskSchema(id=str(uuid4), title=payload.title, completed=False)
    tasks.append(new_task)
