from fastapi import APIRouter, Depends, HTTPException, Response
import jwt


router = APIRouter(prefix='/auth',tags=['Auth'])


@router.post('/login')
async def login():
    pass