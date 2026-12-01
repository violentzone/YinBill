""" The app module, expose `create_app` to main.py"""
from fastapi import FastAPI
from contextlib import asynccontextmanager

from utils.settings import settings

@asynccontextmanager
async def lifespan(app: FastAPI):
    """ Lifespan of FastAPI app"""

    yield

def create_app():
    """ Create FastAPI app"""
    app = FastAPI(title='YinBill',openapi_url=f'/{settings.API_VERSION}/v1', lifespan=lifespan)
    return app