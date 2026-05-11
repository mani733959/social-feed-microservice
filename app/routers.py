from fastapi import APIRouter
from fastapi import Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models import Post
from app.schemas import PostCreate, PostResponse
import json
from app import cach_service

router = APIRouter()


@router.post("/posts", response_model=PostResponse)

def create_post(
        post: PostCreate,
        db: Session = Depends(get_db)
):

    new_post = Post(**post.dict())

    db.add(new_post)

    db.commit()

    db.refresh(new_post)

    # Cache the new post
    cach_service.redis_client.setex(f"post:{new_post.id}", 60, json.dumps(new_post.dict()))

    return new_post



@router.get("/posts")

def get_posts(
        limit: int = 10,
        offset: int = 0,
        db: Session = Depends(get_db)
):

    posts = db.query(Post).offset(offset).limit(limit).all()

    return posts


# DELETE POST
@router.delete("/posts/{post_id}")

def delete_post(
        post_id: int,
        db: Session = Depends(get_db)
):

    post = db.query(Post)\
        .filter(Post.id == post_id)\
        .first()

    if not post:
        return {
            "message": "Post not found"
        }

    db.delete(post)

    db.commit()

    return {
        "message": "Post deleted successfully"
    }


# TRENDING POSTS
@router.get("/trending")

def trending_posts(
        db: Session = Depends(get_db)
):
    check_cache = cach_service.redis_client.get("trending_posts")
    if check_cache:
        return json.loads(check_cache)

    posts = db.query(Post).all()

    trending = []

    hashtags = [
        "#viral",
        "#trend",
        "#fyp"
    ]

    for post in posts:


        caption = post.caption.lower()

        if any(tag in caption for tag in hashtags):

            trending.append({
                "id": post.id,
                "caption": post.caption,
                "media_url": post.image_url
            })

    cach_service.redis_client.setex("trending_posts", 60, json.dumps(trending[:10]))

    return trending[:10]