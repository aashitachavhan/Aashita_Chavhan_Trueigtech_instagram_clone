from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import user, post, follow, comment, feed

app = FastAPI()

# CORS CONFIG
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React URL
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user.router)
app.include_router(post.router)
app.include_router(follow.router)
app.include_router(comment.router)
app.include_router(feed.router)
