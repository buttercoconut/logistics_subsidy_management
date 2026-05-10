# models/company.py
from sqlalchemy import Column, Integer, String, Date
from . import Base

class Company(Base):
    __tablename__ = "companies"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, unique=True)
    registration_number = Column(String(20), nullable=False, unique=True)
    address = Column(String(255), nullable=False)
    phone = Column(String(20))
    email = Column(String(255))
    created_at = Column(Date, nullable=False)
    updated_at = Column(Date)
