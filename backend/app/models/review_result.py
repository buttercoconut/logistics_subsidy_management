# Review result model
from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from .database import Base

class ReviewResult(Base):
    __tablename__ = "review_result"
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("company.id"))
    approved = Column(Boolean, default=False)
    notes = Column(String)
