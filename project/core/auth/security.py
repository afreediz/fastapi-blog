from datetime import timedelta, datetime, timezone
from config import get_config
from jose import JWTError, jwt
from fastapi import HTTPException, status
from passlib.context import CryptContext

vars = get_config()
password_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str):
    return password_context.hash(password)

def verify_password(plain_password: str, hashed_password: str):
    print(plain_password, hashed_password)
    return password_context.verify(plain_password, hashed_password)

def create_access_token(data: dict):
    payload = data.copy()

    assert vars.TOKEN_EXPIRE_DAYS is not None
    expire = datetime.now(tz=timezone.utc) + timedelta(days=int(vars.TOKEN_EXPIRE_DAYS))
    payload.update({'exp':expire})
    
    assert vars.JWT_SECRET_KEY is not None
    return jwt.encode(payload, vars.JWT_SECRET_KEY)

def get_token_payload(token: str):
    try:
        assert vars.JWT_SECRET_KEY is not None
        return jwt.decode(token, vars.JWT_SECRET_KEY)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail={'message':'Invalid token'})