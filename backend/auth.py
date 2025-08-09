from fastapi import Depends, HTTPException
from jose import jwt, JWTError
from datetime import datetime, timedelta

SECRETE_KEY = "TEST"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30


def create_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow()+timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRETE_KEY, algorithm=ALGORITHM)

