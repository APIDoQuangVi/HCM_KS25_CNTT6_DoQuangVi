from fastapi import FastAPI, Depends
from database import engine, Base,get_db
from sqlalchemy.orm import Session
from models import Orders


app = FastAPI(
    title="Orders Manager System"
)

Base.metadata.create_all(bind=engine)



