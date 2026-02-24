from pydantic import BaseModel
from typing import Optional


class FoodBase(BaseModel):
    title: str

    price: float

    description: Optional[str] = None

    image_url: Optional[str] = None

    rating: Optional[float] = 0.0
    distance: Optional[float] = 0.0
    category: Optional[str] = None


class FoodCreate(FoodBase):
    pass


class Food(FoodBase):
    id: int

    class Config:
        from_attributes = True
