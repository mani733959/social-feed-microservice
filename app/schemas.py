from pydantic import BaseModel

class PostCreate(BaseModel):

    user_id: int
    caption: str
    media_url: str
    bitrate_status: str


class PostResponse(PostCreate):

    id: int

    class Config:
        from_attributes = True