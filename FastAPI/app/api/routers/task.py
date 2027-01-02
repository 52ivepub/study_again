from fastapi import FastAPI, status, Depends, APIRouter
from sqlalchemy import select
from sqlalchemy.orm import Session
from db.session import engine, get_db
from schemas.task import TaskSchema, TaskUpdateSchema, TaskCreateSchema
from models.task import TaskORM
from services.task import TaskService

router = APIRouter(prefix='/tasks')

@router.get('')
def read_tasks() -> list[TaskSchema]:
    return TaskService(). list_tasks()


@router.post('', status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreateSchema) -> TaskSchema:
    ...


@router.patch('/{task_id}')
def update_task(task_id: str, payload: TaskUpdateSchema)-> TaskSchema:
    ...


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str):
    ...
