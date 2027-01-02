from contextlib import asynccontextmanager
from fastapi import FastAPI, status, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy import select
from sqlalchemy.orm import Session
from models.base import Base
from db.session import engine, get_db
from schemas.task import TaskSchema, TaskUpdateSchema, TaskCreateSchema
from models.task import TaskORM



# npm start
# uvicorn main:app --port  8080 --reload
# pip install "psycopg[binary]" SQLAlchemy


# Создает таблицу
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





