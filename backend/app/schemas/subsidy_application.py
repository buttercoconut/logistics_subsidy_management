# schemas/subsidy_application.py
from pydantic import BaseModel
from typing import Optional

class SubsidyApplicationBase(BaseModel):
    company_id: int
    amount: int

class SubsidyApplicationCreate(SubsidyApplicationBase):
    pass

class SubsidyApplicationUpdate(BaseModel):
    amount: Optional[int] = None

class SubsidyApplication(SubsidyApplicationBase):
    id: int
    status: str
    created_at: str

    class Config:
        orm_mode = True
