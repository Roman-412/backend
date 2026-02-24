from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from models.cart_model import Cart, CartItem
from models.user_model import User
from models.food_model import Food
from schemas.cart_schema import CartCreate, CartSchema, CartItemCreate, CartItemSchema

router = APIRouter(
    prefix="/carts",
    tags=["Carts"]
)

# Cart CRUD Operations
@router.post("/", response_model=CartSchema)
def create_cart(cart: CartCreate, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == cart.user_id).first()
    if not user:
        raise HTTPException(status_code=400, detail="User does not exist")

    new_cart = Cart(
        user_id=cart.user_id,
        delivery_type=cart.delivery_type,
        delivery_charge=cart.delivery_charge,
        street=cart.street,
        street_num=cart.street_num,
        house=cart.house,
        floor=cart.floor,
        full_address=cart.full_address,
        tip_amount=cart.tip_amount,
        customer_name=cart.customer_name,
        customer_phone=cart.customer_phone,
        promo_code=cart.promo_code,
        promo_discount=cart.promo_discount,
        subtotal=cart.subtotal,
        total_amount=cart.total_amount
    )

    db.add(new_cart)
    db.commit()
    db.refresh(new_cart)
    return new_cart

@router.get("/", response_model=list[CartSchema])
def get_all_carts(db: Session = Depends(get_db)):
    return db.query(Cart).all()

@router.get("/{cart_id}", response_model=CartSchema)
def get_cart(cart_id: int, db: Session = Depends(get_db)):
    cart = db.query(Cart).filter(Cart.id == cart_id).first()
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")
    return cart

@router.get("/user/{user_id}", response_model=CartSchema)
def get_user_cart(user_id: int, db: Session = Depends(get_db)):
    cart = db.query(Cart).filter(Cart.user_id == user_id).first()
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found for this user")
    return cart

@router.put("/{cart_id}", response_model=CartSchema)
def update_cart(cart_id: int, data: CartCreate, db: Session = Depends(get_db)):
    cart = db.query(Cart).filter(Cart.id == cart_id).first()
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")

    cart.delivery_type = data.delivery_type
    cart.delivery_charge = data.delivery_charge
    cart.street = data.street
    cart.street_num = data.street_num
    cart.house = data.house
    cart.floor = data.floor
    cart.full_address = data.full_address
    cart.tip_amount = data.tip_amount
    cart.customer_name = data.customer_name
    cart.customer_phone = data.customer_phone
    cart.promo_code = data.promo_code
    cart.promo_discount = data.promo_discount
    cart.subtotal = data.subtotal
    cart.total_amount = data.total_amount

    db.commit()
    db.refresh(cart)
    return cart

@router.delete("/{cart_id}")
def delete_cart(cart_id: int, db: Session = Depends(get_db)):
    cart = db.query(Cart).filter(Cart.id == cart_id).first()
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")

    db.delete(cart)
    db.commit()
    return {"message": "Cart deleted successfully"}

# Cart Item CRUD Operations
@router.post("/{cart_id}/items", response_model=CartItemSchema)
def add_item_to_cart(cart_id: int, item: CartItemCreate, db: Session = Depends(get_db)):
    cart = db.query(Cart).filter(Cart.id == cart_id).first()
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")

    food = db.query(Food).filter(Food.id == item.food_id).first()
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")

    # Check if item already exists in cart
    existing_item = db.query(CartItem).filter(
        CartItem.cart_id == cart_id,
        CartItem.food_id == item.food_id
    ).first()

    if existing_item:
        # Update quantity and total price
        existing_item.quantity += item.quantity
        existing_item.total_price = existing_item.quantity * existing_item.price
    else:
        # Create new cart item
        new_item = CartItem(
            cart_id=cart_id,
            food_id=item.food_id,
            food_title=item.food_title,
            food_image=item.food_image,
            price=item.price,
            quantity=item.quantity,
            total_price=item.price * item.quantity
        )
        db.add(new_item)

    # Update cart totals
    update_cart_totals(cart_id, db)
    
    db.commit()
    
    if existing_item:
        db.refresh(existing_item)
        return existing_item
    else:
        db.refresh(new_item)
        return new_item

@router.get("/{cart_id}/items", response_model=list[CartItemSchema])
def get_cart_items(cart_id: int, db: Session = Depends(get_db)):
    cart = db.query(Cart).filter(Cart.id == cart_id).first()
    if not cart:
        raise HTTPException(status_code=404, detail="Cart not found")
    
    return cart.items

@router.put("/{cart_id}/items/{item_id}", response_model=CartItemSchema)
def update_cart_item(cart_id: int, item_id: int, quantity: int, db: Session = Depends(get_db)):
    item = db.query(CartItem).filter(
        CartItem.id == item_id,
        CartItem.cart_id == cart_id
    ).first()
    
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")

    item.quantity = quantity
    item.total_price = item.quantity * item.price

    # Update cart totals
    update_cart_totals(cart_id, db)
    
    db.commit()
    db.refresh(item)
    return item

@router.delete("/{cart_id}/items/{item_id}")
def remove_cart_item(cart_id: int, item_id: int, db: Session = Depends(get_db)):
    item = db.query(CartItem).filter(
        CartItem.id == item_id,
        CartItem.cart_id == cart_id
    ).first()
    
    if not item:
        raise HTTPException(status_code=404, detail="Cart item not found")

    db.delete(item)
    
    # Update cart totals
    update_cart_totals(cart_id, db)
    
    db.commit()
    return {"message": "Item removed from cart"}

# Helper function to update cart totals
def update_cart_totals(cart_id: int, db: Session):
    cart = db.query(Cart).filter(Cart.id == cart_id).first()
    if not cart:
        return

    # Calculate subtotal from cart items
    items = db.query(CartItem).filter(CartItem.cart_id == cart_id).all()
    subtotal = sum(item.total_price for item in items)
    
    # Calculate total with delivery and discounts
    total = subtotal + cart.delivery_charge - cart.promo_discount + cart.tip_amount
    
    cart.subtotal = subtotal
    cart.total_amount = total

