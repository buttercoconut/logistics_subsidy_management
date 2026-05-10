# Subsidy application model
from sqlalchemy import Column, Integer, Float, String, ForeignKey
from .database import Base

class SubsidyApplication(Base):
    __tablename__ = "subsidy_application"
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("company.id"))
    amount = Column(Float)
    description = Column(String)
    status = Column(String, default="PENDING")
    created_at = Column(String)
    approved_at = Column(String, nullable=True)
    approved_by = Column(Integer, nullable=True)
