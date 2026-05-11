from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import DateTime

from sqlalchemy.sql import func

from app.database import Base

class Post(Base):

    __tablename__ = "posts"

    id = Column(Integer, primary_key=True, index=True)

    user_id = Column(Integer,nullable=False)

    caption = Column(String, nullable=False )

    media_url = Column(String, nullable=True)

    bitrate_status = Column(String, nullable=True)

    timestamp = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )