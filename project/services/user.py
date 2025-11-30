from infra.db import db
from views.request_schema import LoginUserReq, RegisterUserReq
from views.response_schema import LoginUserRes, RegisterUserRes
from models import User
from fastapi import HTTPException, status
from typing import Tuple, List
from core.auth.security import create_access_token
import sqlalchemy as sa

class UserService:

    @staticmethod
    async def login(credentials:LoginUserReq):
        async with db.Session() as session:
            user = await session.execute(
                sa.select(User.id, User.name, User.password).where(User.email == credentials.email)
            )
            user:List[Tuple[str, str]] = user.all()
            print(user)
            if not user:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail={
                        'message': 'User not found'
                    }
                )
            
            user_obj = user[0]
            if user_obj[2] != credentials.password:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail={
                        'message': 'User password incorrect'
                    }
                )
            
            token = create_access_token({"id":user_obj[0]})

            return LoginUserRes(name=user_obj[1], access_token=token)
        
    @staticmethod
    async def register(details:RegisterUserReq):
        async with db.Session() as session:
            user = User(
                name=details.name,
                email=details.email,
                password=details.password
            )

            session.add(user)
            await session.commit()

            return RegisterUserRes(id=details.id)