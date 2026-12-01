""" The app module, expose `create_app` to main.py"""
from fastapi import FastAPI
from contextlib import asynccontextmanager


@asynccontextmanager
async def lifespan(app: FastAPI):
    """ Lifespan of FastAPI app"""

    yield

def create_app():
    """ Create FastAPI app"""
    app = FastAPI(title='', lifespan=lifespan)