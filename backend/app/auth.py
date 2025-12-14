from passlib.context import CryptContext
from jose import jwt, JWTError
from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from bson import ObjectId
from app.database import users
import hashlib

SECRET_KEY = "SECRET123"
ALGORITHM = "HS256"

# ✅ FIX: use bcrypt_sha256
# Use a scheme that doesn't suffer from bcrypt's 72-byte input limit by default
pwd_context = CryptContext(
    schemes=["pbkdf2_sha256", "bcrypt_sha256"],
    deprecated="auto"
)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# ✅ NO truncation
def _normalize_password_for_hashing(password: str) -> str:
    """If password bytes exceed bcrypt's 72-byte limit, return a stable
    pre-hash (SHA-256 hex). Otherwise return the original password.

    This keeps verification compatible because we apply the same normalization
    at verification time.
    """
    if not isinstance(password, str):
        # ensure we always work with str
        password = str(password)

    b = password.encode("utf-8", errors="ignore")
    if len(b) > 72:
        # return hex digest (ascii) of sha256 — length 64, safe for all handlers
        return hashlib.sha256(b).hexdigest()
    return password


def hash_password(password: str) -> str:
    norm = _normalize_password_for_hashing(password)
    return pwd_context.hash(norm)

def verify_password(password: str, hashed: str) -> bool:
    norm = _normalize_password_for_hashing(password)
    return pwd_context.verify(norm, hashed)

def create_token(data: dict):
    return jwt.encode(data, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id = payload.get("id")
        if not user_id:
            raise JWTError()

        user = users.find_one({"_id": ObjectId(user_id)})
        if not user:
            raise JWTError()

        return user["_id"]

    except JWTError:
        raise HTTPException(status_code=401, detail="Invalid token")
