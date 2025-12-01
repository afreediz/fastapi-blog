from fastapi import APIRouter, Depends, status
from views.request_schema import LoginUserReq, RegisterUserReq
from views.response_schema import LoginUserRes, ProfileRes, GeneralRes
from services.user import UserService
from core.auth.middlewares import authenticate
from models import User

user_router = APIRouter(tags=['user'], prefix='/user')

@user_router.post("/login", status_code=status.HTTP_200_OK, response_model=LoginUserRes)
async def login(credentials: LoginUserReq):
    res = await UserService.login(credentials=credentials)
    return res

@user_router.post("/register", status_code=status.HTTP_200_OK, response_model=GeneralRes)
async def register(details: RegisterUserReq):
    res = await UserService.register(details=details)
    return res

@user_router.get('/profile', status_code=status.HTTP_200_OK, response_model=ProfileRes)
async def profile(
    user:User = Depends(authenticate)
):
    return ProfileRes(
        name=user.name,
        email=user.email
    )

@user_router.delete('/me', status_code=status.HTTP_200_OK, response_model=GeneralRes)
async def delete_account(user:User = Depends(authenticate)):
    await UserService.delete_account(user.id)
    return GeneralRes(message="successfully deleted account")