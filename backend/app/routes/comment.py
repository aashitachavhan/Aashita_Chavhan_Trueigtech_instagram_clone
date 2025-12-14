from fastapi import APIRouter, Depends
from bson import ObjectId
from app.models import Comment
from app.auth import get_current_user
from app.database import comments

router = APIRouter()

@router.post("/comment/{post_id}")
def add_comment(post_id: str, comment: Comment, current_user=Depends(get_current_user)):
    comments.insert_one({
        "post_id": ObjectId(post_id),
        "user_id": current_user,
        "text": comment.text
    })
    return {"message": "Comment added"}

@router.get("/comments/{post_id}")
def get_comments(post_id: str):
    post_comments = comments.find({"post_id": ObjectId(post_id)})
    return list(post_comments)
