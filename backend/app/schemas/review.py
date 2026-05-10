# schemas/review.py
from pydantic import BaseModel
from typing import Optional

class ReviewBase(BaseModel):
    application_id: int
    reviewer_id: int
    comments: Optional[str] = None

class ReviewCreate(ReviewBase):
    pass

class Review(ReviewBase):
    id: int
    created_at: str

    class Config:
        orm_mode = True
