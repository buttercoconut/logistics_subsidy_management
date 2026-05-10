# schemas/payment_info.py
from pydantic import BaseModel
from datetime import date

class PaymentInfoBase(BaseModel):
    subsidy_application_id: int
    amount_paid: int
    payment_method: str | None = None

class PaymentInfoCreate(PaymentInfoBase):
    pass

class PaymentInfoUpdate(PaymentInfoBase):
    amount_paid: int | None = None
    payment_method: str | None = None

class PaymentInfoInDBBase(PaymentInfoBase):
    id: int
    paid_at: date

    class Config:
        orm_mode = True

class PaymentInfo(PaymentInfoInDBBase):
    pass
