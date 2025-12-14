from fastapi import APIRouter, Depends
from app.auth import get_current_user
from app.database import users, posts

router = APIRouter()

@router.get("/feed")
def get_feed(current_user=Depends(get_current_user)):
    user = users.find_one({"_id": current_user})
    following = user["following"]
    feed_posts = posts.find({"user_id": {"$in": following}})
    return list(feed_posts)
