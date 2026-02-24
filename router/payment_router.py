from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.payment_model import Payment
from schemas.payment_schema import PaymentCreate

router = APIRouter(prefix="/payments", tags=["Payments"])

@router.post("/")
def create_payment(payment: PaymentCreate, db: Session = Depends(get_db)):
    new_payment = Payment(
        order_id=payment.order_id,
        user_name=payment.user_name,
        phone=payment.phone,
        payment_method=payment.payment_method,
        amount=payment.amount,
        payment_status="success"
    )
    db.add(new_payment)
    db.commit()
    db.refresh(new_payment)

    return {
        "message": "Payment successful",
        "payment_id": new_payment.id
    }
