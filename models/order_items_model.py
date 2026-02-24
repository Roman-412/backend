
from sqlalchemy import Column, Integer, Float, ForeignKey, String
from sqlalchemy.orm import relationship
from database import Base




class OrderItem(Base):
    __tablename__ = "order_items"

    id = Column(Integer, primary_key=True, index=True)
    order_id = Column(Integer, ForeignKey("orders.id"), nullable=False)
    food_id = Column(Integer, ForeignKey("foods.id"), nullable=False)
    food_title = Column(String, nullable=False)

    price = Column(Float, nullable=False)
    quantity = Column(Integer, default=1)
    total_price = Column(Float)

    order = relationship("Order", back_populates="items")
    food = relationship("Food", back_populates="order_items")


