# Review service
from .database import get_db
from .models.review_result import ReviewResult

class ReviewService:
    def __init__(self, db):
        self.db = db

    def submit_review(self, review_data):
        review = ReviewResult(**review_data)
        self.db.add(review)
        self.db.commit()
        self.db.refresh(review)
        return review
