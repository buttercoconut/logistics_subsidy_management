# payment API
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..services.payment_service import PaymentService

router = APIRouter()

@router.post("/")
def create_payment(payment_data: dict, db: Session = Depends(get_db)):
    service = PaymentService(db)
    return service.record_payment(payment_data)
