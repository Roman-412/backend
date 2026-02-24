from sqlalchemy import Column, Integer, Float, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base


class Cart(Base):
    __tablename__ = "carts"

    id = Column(Integer, primary_key=True, index=True)
    
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    delivery_type = Column(String, default="home")   
    delivery_charge = Column(Float, default=30)
    street = Column(String)
    house = Column(String)
    floor = Column(String)
    street_num = Column(String)
    full_address = Column(String)
    tip_amount = Column(Float, default=0)
    customer_name = Column(String, nullable=True)
    customer_phone = Column(String, nullable=True)
    promo_code = Column(String, nullable=True)
    promo_discount = Column(Float, default=0)
    subtotal = Column(Float, nullable=False)
    total_amount = Column(Float, nullable=False)


    user = relationship("User", back_populates="carts")
    items = relationship("CartItem", back_populates="cart")


class CartItem(Base):
    __tablename__ = "cart_items"

    id = Column(Integer, primary_key=True, index=True)
    cart_id = Column(Integer, ForeignKey("carts.id"))
    food_id = Column(Integer, ForeignKey("foods.id"))
    food_title = Column(String, nullable=False)
    food_image = Column(String)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, default=1)
    total_price = Column(Float)

    # Relationships
    cart = relationship("Cart", back_populates="items")
    food = relationship("Food")




