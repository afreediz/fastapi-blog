from infra.db import db
from views.request_schema import LoginUserReq, RegisterUserReq
from views.response_schema import LoginUserRes, GeneralRes
from models import User
from fastapi import HTTPException, status
from typing import Tuple, List
from core.auth.security import create_access_token, hash_password, verify_password
from typing import Sequence
from sqlalchemy import Row
import sqlalchemy as sa

import logging
logger = logging.getLogger(__name__)

class UserService:

    @staticmethod
    async def login(credentials:LoginUserReq):
        try:
            async with db.Session() as session:        
                user_row = await session.execute(
                    sa.select(User.id, User.name, User.password).where(User.email == credentials.email)
                )
                
            user:Sequence[Row[Tuple[int, str, str]]] = user_row.all()
            if not user:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail={
                        'message': 'User not found'
                    }
                )
            
            user_obj = user[0]
            if not verify_password(credentials.password, user_obj[2]):
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail={
                        'message': 'User password incorrect'
                    }
                )
                
            token = create_access_token({"id":user_obj[0]})
            return LoginUserRes(name=user_obj[1], access_token=token)
        
        except HTTPException:
            raise
        except Exception as e:
            logger.info(e)
            raise HTTPException(status_code=status.HTTP_200_OK, detail={'message':'Internal server error'})
        
    @staticmethod
    async def register(details:RegisterUserReq):
        try:
            async with db.Session() as session:
                user = User(
                    name=details.name,
                    email=details.email,
                    password=hash_password(details.password)
                )

                session.add(user)
                await session.commit()

                return GeneralRes(message="User created successfully")
        except HTTPException:
            raise
        except Exception as e:
            logger.info(e)
            raise HTTPException(status_code=status.HTTP_200_OK, detail={'message':'Internal server error'})
        
    @staticmethod
    async def delete_account(user_id: int):
        try:
            async with db.Session() as session:
                await session.execute(
                    sa.delete(User).where(User.id == user_id)
                )
                await session.commit()
        except HTTPException:
            raise

        except Exception as e:
            logger.info(e)
            raise HTTPException(status_code=status.HTTP_200_OK, detail={'message':'Internal server error'})