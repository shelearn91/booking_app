from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from jose import JWTError, jwt
from passlib.context import CryptContext
from datetime import datetime, timedelta
from typing import Optional

# Create the FastAPI app
app = FastAPI()

# Dummy user data
fake_users_db = {
    "alice": {
        "username": "alice",
        "full_name": "Alice Anderson",
        "hashed_password": "$2b$12$yM6xRfQ7zSIx029yMExdr.bx9OzIfFznEkxOR.tMMPsBL3BVSJco.",  # 'secret'
    },
    "bob": {
        "username": "bob",
        "full_name": "Bob Brown",
        "hashed_password": "$2b$12$rUcv9zqSl1xFFZVfYX7lwOnz/NfNppULfZj9GVvwA4kq1bAVPo7Be",  # password: 1234
    }
}

# Dummy records (user-specific data)
user_records = {
    "alice": ["Order #1001", "Order #1002"],
    "bob": ["Order #2001"]
}

# Constants for JWT
SECRET_KEY = "your_secret_key"  # Change this in real apps!
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# OAuth2 scheme for token extraction
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

# ----------------- Utility Functions ------------------

def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def authenticate_user(username: str, password: str):
    user = fake_users_db.get(username)
    if not user or not verify_password(password, user["hashed_password"]):
        return False
    return user

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(token: str = Depends(oauth2_scheme)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Invalid token or expired",
    )
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if not username or username not in fake_users_db:
            raise credentials_exception
        return fake_users_db[username]
    except JWTError:
        raise credentials_exception

# ----------------- API Endpoints ------------------

@app.post("/token")
def login(form_data: OAuth2PasswordRequestForm = Depends()):
    user = authenticate_user(form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password"
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user["username"]},
        expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}

@app.get("/users/me")
def read_users_me(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        if not username:
            raise HTTPException(status_code=401, detail="Invalid token")
        return {"username": username}
    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")

@app.get("/records")
def get_user_records(current_user: dict = Depends(get_current_user)):
    username = current_user["username"]
    records = user_records.get(username, [])
    return {"username": username, "records": records}

######################
#fetch your password or create hash key run code on python terminal

from passlib.context import CryptContext
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
print(pwd_context.hash("secret"))


##############################
OAUTH Token type - SHASH256, RHAS (try all type oauth token in code and his use case)

make db store user_name and his hashId for login
create ACCESS_TOKEN_EXPIRE_MINUTES

taken any sample for user login page .
