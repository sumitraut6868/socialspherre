from fastapi import FastAPI
from app.database import Base, engine
from app.models.role import Role
from app.models.user import User
from app.models.user_profile import UserProfile
from app.models.post import Post
from app.models.post_image import PostImage
from app.models.comment import Comment
from app.models.like import Like
from app.models.hashtag import Hashtag
from app.models.post_hashtag import PostHashtag
from app.models.follow import Follow
from app.models.friend_request import FriendRequest
from app.models.saved_post import SavedPost
from app.models.notification import Notification
from app.models.conversation import Conversation
from app.models.conversation_member import ConversationMember
from app.models.message import Message
from app.models.story import Story
from app.models.story_view import StoryView
from app.models.reel import Reel
from app.models.reel_like import ReelLike
from app.models.reel_comment import ReelComment
from app.models.report import Report

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="CodeVerse API",
    description="Social Media Platform using FastAPI",
    version="1.0.0"
)

from app.routers import (
    auth,
    user,
    post,
    comment,
    like,
    upload,
    follow,
    saved_post,
    notification,
    chat,
    story,
    reel,
    admin,
)

app.include_router(auth.router)
app.include_router(user.router)
app.include_router(post.router)
app.include_router(comment.router)
app.include_router(like.router)
app.include_router(upload.router)
app.include_router(follow.router)
app.include_router(saved_post.router)
app.include_router(notification.router)
app.include_router(chat.router)
app.include_router(story.router)
app.include_router(reel.router)
app.include_router(admin.router)


@app.get("/")
def home():
    return {
        "status": "success",
        "message": "Welcome to CodeVerse API 🚀",
        "version": "1.0.0"
    }