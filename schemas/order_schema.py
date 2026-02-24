from pydantic import BaseModel
from typing import List, Optional


# -------- ORDER ITEM SCHEMA --------
class OrderItemCreate(BaseModel):
    food_id: int
    food_title: str
    price: float
    quantity: int


class OrderItemResponse(BaseModel):
    id: int
    food_id: int
    food_title: str
    price: float
    quantity: int
    total_price: float

    class Config:
        from_attributes = True


# -------- ORDER SCHEMA --------
class OrderCreate(BaseModel):
    user_id: int
    street: str
    street_num: Optional[str] = None
    house: str
    floor: Optional[str] = None
    delivery_type: str = "home"
    delivery_charge: float = 30.0
    tip_amount: float = 0.0
    promo_code: Optional[str] = None
    promo_discount: float = 0.0
    payment_method: str
    customer_name: str
    customer_phone: str
    items: List[OrderItemCreate]


class OrderResponse(BaseModel):
    id: int
    user_id: int
    street: str
    street_num: Optional[str] = None
    house: str
    floor: Optional[str] = None
    delivery_type: str
    delivery_charge: float
    tip_amount: float
    promo_code: Optional[str] = None
    promo_discount: float
    payment_method: str
    customer_name: str
    customer_phone: str
    total_amount: float
    items: List[OrderItemResponse]

    class Config:
        from_attributes = True
