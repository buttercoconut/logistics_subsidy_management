# Payment service
from .database import get_db
from .models.payment_info import PaymentInfo

class PaymentService:
    def __init__(self, db):
        self.db = db

    def record_payment(self, payment_data):
        payment = PaymentInfo(**payment_data)
        self.db.add(payment)
        self.db.commit()
        self.db.refresh(payment)
        return payment
