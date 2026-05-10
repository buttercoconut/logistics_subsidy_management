# schemas/payment.py
from pydantic import BaseModel
from typing import Optional

class PaymentBase(BaseModel):
    application_id: int
    amount: int

class PaymentCreate(PaymentBase):
    pass

class Payment(PaymentBase):
    id: int
    created_at: str

    class Config:
        orm_mode = True
