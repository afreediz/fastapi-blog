from datetime import timedelta, datetime, timezone
from config import get_config
from jose import JWTError, jwt
from fastapi import HTTPException, status

vars = get_config()

def create_access_token(data: dict):
    payload = data.copy()

    expire = datetime.now(tz=timezone.utc) + timedelta(days=int(vars.TOKEN_EXPIRE_DAYS))
    payload.update({'exp':expire})
    
    return jwt.encode(payload, vars.JWT_SECRET_KEY)

def get_token_payload(token: str):
    try:
        return jwt.decode(token, vars.JWT_SECRET_KEY)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={'message':'Invalid token'})