from fastapi import APIRouter, Depends, HTTPException, Response

router = APIRouter(prefix='/auth',tags=['Auth'])


@router.post('/login')
async def login():
    pass