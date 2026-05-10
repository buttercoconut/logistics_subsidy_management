# schemas/review_result.py
from pydantic import BaseModel
from datetime import date

class ReviewResultBase(BaseModel):
    subsidy_application_id: int
    reviewer_id: int
    decision: str
    comments: str | None = None

class ReviewResultCreate(ReviewResultBase):
    pass

class ReviewResultUpdate(ReviewResultBase):
    decision: str | None = None

class ReviewResultInDBBase(ReviewResultBase):
    id: int
    reviewed_at: date

    class Config:
        orm_mode = True

class ReviewResult(ReviewResultInDBBase):
    pass
