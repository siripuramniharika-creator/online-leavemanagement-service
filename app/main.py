from fastapi import FastAPI
from fastapi import APIRouter
from app.db.session import engine
from app.model.base import Base

# import models
from app.model import requests,role,staff,student,year

#import api
from app.api import common,leave_history,staff,student,utils

app = FastAPI()
router = APIRouter()
# create tables
Base.metadata.create_all(bind=engine)

app.include_router(common.router)
app.include_router(leave_history.router)
app.include_router(staff.router)
app.include_router(student.router)
app.include_router(utils.router)