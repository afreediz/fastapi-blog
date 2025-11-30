from fastapi import APIRouter, Depends, Query, status
from views.request_schema import LoginUserReq, RegisterUserReq
from views.response_schema import LoginUserRes, RegisterUserRes
from services.user import UserService
from core.auth.middlewares import authenticate
from models import User

user_router = APIRouter(tags=['user'], prefix='/user')

@user_router.post("/login", status_code=status.HTTP_200_OK, response_model=LoginUserRes)
async def login(credentials: LoginUserReq):
    res = await UserService.login(credentials=credentials)
    return res

@user_router.post("/register", status_code=status.HTTP_200_OK, response_model=RegisterUserRes)
async def register(details: RegisterUserReq):
    res = await UserService.register(details=details)
    return res

@user_router.get('/check_auth', status_code=status.HTTP_200_OK, response_model=RegisterUserRes)
async def test_auth(
    user:User = Depends(authenticate)
):
    return RegisterUserRes(id=user.id)