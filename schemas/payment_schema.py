from pydantic import BaseModel

class PaymentCreate(BaseModel):
    order_id: int
    user_name: str
    phone: str
    payment_method: str
    amount: float
