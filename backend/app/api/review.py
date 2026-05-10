# review API
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..services.review_service import ReviewService

router = APIRouter()

@router.post("/")
def submit_review(review_data: dict, db: Session = Depends(get_db)):
    service = ReviewService(db)
    return service.submit_review(review_data)
