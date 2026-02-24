from pydantic import BaseModel
from typing import List, Optional
class CartItemBase(BaseModel):
    food_id: int
    food_title: str
    food_image: Optional[str] = None
    price: float
    quantity: int = 1

class CartItemCreate(CartItemBase):
    pass

class CartItemSchema(CartItemBase):
    id: int
    cart_id: int
    total_price: float

class CartBase(BaseModel):
    user_id: int

    delivery_type: str
    delivery_charge: float

    street: Optional[str] = None
    street_num: Optional[str] = None
    house: Optional[str] = None
    floor: Optional[str] = None
    full_address: Optional[str] = None

    tip_amount: float
    customer_name: Optional[str] = None
    customer_phone: Optional[str] = None
    promo_code: Optional[str] = None
    promo_discount: float

    subtotal: float
    total_amount: float


class CartCreate(CartBase):
    pass


class CartSchema(CartBase):
    id: int
    items: List[CartItemSchema] = []


