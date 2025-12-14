from fastapi import APIRouter, Depends
from bson import ObjectId
from app.models import Post
from app.auth import get_current_user
from app.database import posts

router = APIRouter()

@router.post("/posts")
def create_post(post: Post, current_user=Depends(get_current_user)):
    post_dict = post.dict()
    post_dict["user_id"] = current_user
    post_dict["likes"] = []
    posts.insert_one(post_dict)
    return {"message": "Post created"}

@router.post("/like/{post_id}")
def like(post_id: str, current_user=Depends(get_current_user)):
    posts.update_one(
        {"_id": ObjectId(post_id)},
        {"$addToSet": {"likes": current_user}}
    )
    return {"message": "Liked"}

@router.post("/unlike/{post_id}")
def unlike(post_id: str, current_user=Depends(get_current_user)):
    posts.update_one(
        {"_id": ObjectId(post_id)},
        {"$pull": {"likes": current_user}}
    )
    return {"message": "Unliked"}

@router.get("/posts/user/{user_id}")
def get_user_posts(user_id: str):
    user_posts = posts.find({"user_id": ObjectId(user_id)})
    return list(user_posts)