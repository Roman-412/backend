from sqlalchemy import Column, Integer, String, Float,ForeignKey
from database import Base
from sqlalchemy.orm import relationship


class Food(Base):
    __tablename__ = "foods"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)

    description = Column(String)
    price = Column(Float, nullable=False)
    image_url = Column(String)
    rating = Column(Float, default=0.0)
    distance = Column(Float, default=0.0)
    category = Column(String)

    orders = relationship("Order", back_populates="food")
    vendor_id = Column(Integer, ForeignKey("vendors.id"))
    vendor = relationship("Vendor", back_populates="foods")
    order_items = relationship("OrderItem", back_populates="food")