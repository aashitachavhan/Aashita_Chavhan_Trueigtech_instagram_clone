from fastapi import APIRouter, Depends
from bson import ObjectId
from app.auth import get_current_user
from app.database import users

router = APIRouter()

@router.post("/follow/{user_id}")
def follow(user_id: str, current_user=Depends(get_current_user)):
    users.update_one(
        {"_id": current_user},
        {"$addToSet": {"following": ObjectId(user_id)}}
    )
    users.update_one(
        {"_id": ObjectId(user_id)},
        {"$addToSet": {"followers": current_user}}
    )
    return {"message": "Followed"}

@router.post("/unfollow/{user_id}")
def unfollow(user_id: str, current_user=Depends(get_current_user)):
    users.update_one(
        {"_id": current_user},
        {"$pull": {"following": ObjectId(user_id)}}
    )
    users.update_one(
        {"_id": ObjectId(user_id)},
        {"$pull": {"followers": current_user}}
    )
    return {"message": "Unfollowed"}
