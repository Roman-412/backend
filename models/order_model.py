from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    food_id = Column(Integer, ForeignKey("foods.id"))
    street = Column(String, nullable=False)
    street_num = Column(String)
    house = Column(String, nullable=False)
    floor = Column(String)
    customer_name = Column(String, nullable=False)
    customer_phone = Column(String, nullable=False)

    delivery_type = Column(String, default="home")
    delivery_charge = Column(Float, default=30)
    tip_amount = Column(Float, default=0)
    promo_code = Column(String, nullable=True)
    promo_discount = Column(Float, default=0)

    payment_method = Column(String, nullable=False)
    total_amount = Column(Float, nullable=False)

    user = relationship("User", back_populates="orders")
    items = relationship("OrderItem", back_populates="order", cascade="all, delete")
    payment = relationship("Payment", back_populates="order", uselist=False)
    food = relationship("Food", back_populates="orders")