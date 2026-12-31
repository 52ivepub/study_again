# 4.48.51
from contextlib import asynccontextmanager

from fastapi import FastAPI, status, Depends
from pydantic import BaseModel
from uuid import uuid4
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column, Session

# npm start
# uvicorn main:app --port  8080 --reload
# pip install "psycopg[binary]" SQLAlchemy

DATABASE_URL = "postgresql+psycopg://postgres:admin@127.0.0.1:5432/postgres"
engine = create_engine(url=DATABASE_URL)
Sessionlocal = sessionmaker(bind=engine)

class Base(DeclarativeBase):
    id: Mapped[str] = mapped_column(primary_key=True, default=lambda : str(uuid4()))


class TaskORM(Base):
    __tablename__ = 'tasks'

    title: Mapped[str]
    completed: Mapped[bool] = mapped_column(default=False)

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield



app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
)


@app.get('/')
def read_base_page():
    return {"message": "hello world"}


class TaskSchema(BaseModel):
    id: str
    title: str
    completed: bool


class CategoriesSchema(BaseModel):
    id: str
    name: str
    completed: bool


class TaskCreateSchema(BaseModel):
    title: str


class CategoriesCreateSchema(BaseModel):
    name: str


class TaskUpdateSchema(BaseModel):
    title: str | None = None
    completed: bool | None = None


class CategoryUpdateSchema(BaseModel):
    name: str | None = None
    completed: bool | None = None


tasks: list[TaskSchema] = []
categories: list[CategoriesSchema] = []



def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()


def task_orm_to_model(task_orm: TaskORM) -> TaskSchema:
    return TaskSchema(id=task_orm.id, title=task_orm.title, completed=task_orm.completed)

@app.get('/tasks')
def read_tasks(db: Session = Depends(get_db)) -> list[TaskSchema]:
    db.scalars(select(TaskORM)).all()
    return tasks


@app.post('/tasks', status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreateSchema, db: Session = Depends(get_db)) -> TaskSchema:
    new_task = TaskSchema(id=str(uuid4()), title=payload.title, completed=False)
    tasks.append(new_task)
    return new_task


@app.patch('/tasks/{task_id}')
def update_task(task_id: str, payload: TaskUpdateSchema, db: Session = Depends(get_db)):
    for task in tasks:
        if task.id == task_id:
            if payload.title:
                task.title = payload.title
            if payload.completed is not None:
                task.completed = payload.completed
            return task


@app.delete("/tasks/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id, db: Session = Depends(get_db)):
    for task in tasks:
        if task.id == task_id:
            tasks.remove(task)


@app.get('/categories')
def read_categories() -> list[CategoriesSchema]:
    return categories


@app.post('/categories', status_code=status.HTTP_201_CREATED)
def create_category(payload: CategoriesCreateSchema) -> CategoriesSchema:
    new_category = CategoriesSchema(id=str(uuid4()), name=payload.name, completed=False)
    categories.append(new_category)
    return new_category


@app.patch('/categories/{category_id}')
def update_task(category_id: str, payload: CategoryUpdateSchema):
    for category in categories:
        if category.id == category_id:
            if payload.name:
                category.name = payload.name
                if payload.completed is not None:
                    category.completed = payload.completed

                return category


@app.delete("/categories/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_category(category_id: str):
    for category in categories:
        if category.id == category_id:
            categories.remove(category)
