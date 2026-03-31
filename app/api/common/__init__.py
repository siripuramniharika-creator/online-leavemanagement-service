from fastapi import APIRouter
from . import common
from .common import router

router = APIRouter()

router.include_router(common.router)