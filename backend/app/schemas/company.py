# Schemas for API requests and responses
from pydantic import BaseModel

class CompanyCreate(BaseModel):
    name: str
    registration_number: str
    address: str
    contact_email: str | None = None
    contact_phone: str | None = None

class CompanyOut(BaseModel):
    id: int
    name: str
    registration_number: str
    address: str
    contact_email: str | None = None
    contact_phone: str | None = None

    class Config:
        orm_mode = True
