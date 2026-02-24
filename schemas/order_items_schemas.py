from pydantic import BaseModel


class OrderItemCreate(BaseModel):
    order_id: int
    food_id: int
    quantity: int
    price: float


class OrderItemSchema(OrderItemCreate):
    id: int
    total_price: float

    class Config:
        from_attributes = True 