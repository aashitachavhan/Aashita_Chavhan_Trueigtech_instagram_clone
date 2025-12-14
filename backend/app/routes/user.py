from fastapi import APIRouter, HTTPException
from app.models import User, Login
from app.database import users
from app.auth import hash_password, verify_password, create_token
from bson import ObjectId

router = APIRouter()

@router.post("/signup")
def signup(user: User):
    if users.find_one({"email": user.email}):
        raise HTTPException(status_code=400, detail="User exists")

    user_dict = user.dict()
    user_dict["password"] = hash_password(user.password)
    user_dict["followers"] = []
    user_dict["following"] = []

    users.insert_one(user_dict)
    return {"message": "User created"}

@router.post("/login")
def login(data: Login):
    user = users.find_one({"email": data.email})
    if not user or not verify_password(data.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_token({"id": str(user["_id"])})
    return {
    "token": token,
    "user_id": str(user["_id"])
}

@router.get("/user/{user_id}")
def get_user(user_id: str):
    user = users.find_one({"_id": ObjectId(user_id)}, {"password": 0})
    user["_id"] = str(user["_id"])
    user["followers_count"] = len(user.get("followers", []))
    user["following_count"] = len(user.get("following", []))
    return user