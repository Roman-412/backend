from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database import get_db
from models.order_model import Order
from models.order_items_model import OrderItem
from schemas.order_schema import OrderCreate, OrderResponse

router = APIRouter(prefix="/orders", tags=["Orders"])


@router.post("/", response_model=OrderResponse)
def create_order(data: OrderCreate, db: Session = Depends(get_db)):

    total_amount = 0

    new_order = Order(
        user_id=data.user_id,
        street=data.street,
        street_num=data.street_num,
        house=data.house,
        floor=data.floor,
        delivery_type=data.delivery_type,
        delivery_charge=data.delivery_charge,
        tip_amount=data.tip_amount,
        promo_code=data.promo_code,
        promo_discount=data.promo_discount,
        payment_method=data.payment_method,
        customer_name=data.customer_name,
        customer_phone=data.customer_phone,
        total_amount=0
    )

    db.add(new_order)
    db.commit()
    db.refresh(new_order)

    for item in data.items:
        item_total = item.price * item.quantity
        total_amount += item_total

        order_item = OrderItem(
            order_id=new_order.id,
            food_id=item.food_id,
            food_title=item.food_title,
            price=item.price,
            quantity=item.quantity,
            total_price=item_total
        )
        db.add(order_item)

    new_order.total_amount = total_amount
    db.commit()
    db.refresh(new_order)

    return new_order
