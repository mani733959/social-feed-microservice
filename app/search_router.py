from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.database import SessionLocal

from app.models import Post
from app.database import get_db

router = APIRouter()



@router.get("/search")

def search_posts(
        query: str,
        db: Session = Depends(get_db)
):

    posts = db.query(Post)\
        .filter(
            Post.caption.ilike(
                f"%{query}%"
            )
        )\
        .all()

    return posts