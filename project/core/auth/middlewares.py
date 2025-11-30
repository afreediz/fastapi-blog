from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from fastapi import Depends, HTTPException, status
from models.user import User
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from config import get_config
from infra.db import db
import sqlalchemy as sa

vars = get_config()
auth_schema = HTTPBearer()

async def authenticate(details:HTTPAuthorizationCredentials=Depends(auth_schema)) -> User|HTTPException:
    try:
        token = details.credentials

        payload = jwt.decode(token, vars.JWT_SECRET_KEY)
        
        time = payload.get('exp')
        cur_time = datetime.now(tz=timezone.utc)
        if datetime.fromtimestamp(time, tz=timezone.utc) < cur_time:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail={'message':'Authentication failed'})
        
        async with db.Session() as session:
            user = await session.execute(sa.select(User).where(User.id==payload.get('id')))
            user = user.scalars().first()

            if user is None:
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED, detail={'message':'User not found'}
                )
            
            return user
        
    except JWTError:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail={'message':'Invalid token'}
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail={'message':'Internal server error'}
        )