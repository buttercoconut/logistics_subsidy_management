# Payment info model
from sqlalchemy import Column, Integer, String, Float, ForeignKey
from .database import Base

class PaymentInfo(Base):
    __tablename__ = "payment_info"
    id = Column(Integer, primary_key=True, index=True)
    company_id = Column(Integer, ForeignKey("company.id"))
    amount = Column(Float)
    status = Column(String, default="PENDING")
