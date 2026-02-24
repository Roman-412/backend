from fastapi import APIRouter, Depends, HTTPException, Form
from sqlalchemy.orm import Session
from database import get_db
from models.food_model import Food
from schemas.food_schema import FoodCreate, Food as FoodSchema

router = APIRouter(prefix="/foods", tags=["Foods"])


# 1. CREATE: Add new food from Admin Page
@router.post("/", response_model=FoodSchema)
def create_food(
    title: str = Form(...),
    description: str = Form(None),
    price: float = Form(...),
    rating: float = Form(0.0),
    distance: float = Form(0.0),
    category: str = Form(None),
    imageUrl: str = Form(...),
    db: Session = Depends(get_db)
):
    new_food = Food(
        title=title,
        description=description,
        price=price,
        image_url=imageUrl,
        rating=rating,
        distance=distance,
        category=category,
    )
    db.add(new_food)
    db.commit()
    db.refresh(new_food)
    return new_food


# 2. READ ALL: For your Home/Menu Page cards with filtering
@router.get("/", response_model=list[FoodSchema])
def get_foods(
    db: Session = Depends(get_db),
    category: str = None,
    min_rating: float = None,
    max_rating: float = None,
    min_price: float = None,
    max_price: float = None,
    max_distance: float = None,
    sort_by: str = "popularity",  # popularity, rating_high, rating_low, price_low, price_high
    search: str = None,
):
    query = db.query(Food)

    # Apply filters
    if category:
        query = query.filter(Food.category.ilike(f"%{category}%"))

    if min_rating:
        query = query.filter(Food.rating >= min_rating)

    if max_rating:
        query = query.filter(Food.rating <= max_rating)

    if min_price:
        query = query.filter(Food.price >= min_price)

    if max_price:
        query = query.filter(Food.price <= max_price)

    if max_distance:
        query = query.filter(Food.distance <= max_distance)

    if search:
        query = query.filter(
            (Food.title.ilike(f"%{search}%")) | (Food.description.ilike(f"%{search}%"))
        )

    # Apply sorting
    if sort_by == "rating_high":
        query = query.order_by(Food.rating.desc())
    elif sort_by == "rating_low":
        query = query.order_by(Food.rating.asc())
    elif sort_by == "price_low":
        query = query.order_by(Food.price.asc())
    elif sort_by == "price_high":
        query = query.order_by(Food.price.desc())
    elif sort_by == "price_50_100":
        query = query.filter(Food.price >= 50, Food.price <= 100)
    elif sort_by == "popularity":
        # Assuming popularity is based on rating for now
        query = query.order_by(Food.rating.desc())
    else:
        query = query.order_by(Food.id)  # Default sort by ID

    return query.all()


# 3. READ ONE: For the Food Detail page (e.g., pongal.html)
@router.get("/{food_id}", response_model=FoodSchema)
def get_food(food_id: int, db: Session = Depends(get_db)):
    food = db.query(Food).filter(Food.id == food_id).first()
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")
    return food


# 4. UPDATE: Change price, title, or rating
@router.put("/{food_id}", response_model=FoodSchema)
def update_food(
    food_id: int,
    title: str = Form(...),
    description: str = Form(None),
    price: float = Form(...),
    rating: float = Form(0.0),
    distance: float = Form(0.0),
    category: str = Form(None),
    imageUrl: str = Form(None),
    db: Session = Depends(get_db)
):
    food = db.query(Food).filter(Food.id == food_id).first()
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")

    food.title = title
    food.description = description
    food.price = price
    food.rating = rating
    food.distance = distance
    food.category = category

    if imageUrl:
        food.image_url = imageUrl

    db.commit()
    db.refresh(food)
    return food


# 5. DELETE: Remove food from the database
@router.delete("/{food_id}")
def delete_food(food_id: int, db: Session = Depends(get_db)):
    food = db.query(Food).filter(Food.id == food_id).first()
    if not food:
        raise HTTPException(status_code=404, detail="Food not found")

    db.delete(food)
    db.commit()
    return {"message": f"Successfully deleted {food.title}"}


# 6. ADD SAMPLE DATA: For testing purposes
@router.post("/add-sample-data")
def add_sample_data(db: Session = Depends(get_db)):
    sample_foods = [
        {
            "title": "Coconut Chutney",
            "description": "A fresh, creamy side dish made with coconut, tempering, and spices.",
            "price": 50.0,
            "image_url": "/assets/Break fast/images 1.jpg",
            "rating": 4.5,
            "distance": 1.2,
            "category": "veg",
        },
        {
            "title": "Pongal",
            "description": "Traditional South Indian rice and lentil dish.",
            "price": 80.0,
            "image_url": "/assets/Break fast/pongal.jpg",
            "rating": 4.2,
            "distance": 0.8,
            "category": "veg",
        },
        {
            "title": "Chicken Biryani",
            "description": "Aromatic rice dish with tender chicken and spices.",
            "price": 150.0,
            "image_url": "/assets/Diner/chicken_biryani.jpg",
            "rating": 4.8,
            "distance": 3.5,
            "category": "non-veg",
        },
        {
            "title": "Paneer Butter Masala",
            "description": "Creamy curry with paneer cubes in rich tomato gravy.",
            "price": 120.0,
            "image_url": "/assets/Lunch/paneer_butter_masala.jpg",
            "rating": 4.3,
            "distance": 2.1,
            "category": "veg",
        },
        {
            "title": "Masala Dosa",
            "description": "Crispy crepe filled with potato masala.",
            "price": 70.0,
            "image_url": "/assets/Breakfast/masala_dosa.jpg",
            "rating": 4.6,
            "distance": 1.5,
            "category": "veg",
        },
    ]

    added_foods = []
    for food_data in sample_foods:
        # Check if food already exists
        existing = db.query(Food).filter(Food.title == food_data["title"]).first()
        if not existing:
            new_food = Food(**food_data)
            db.add(new_food)
            added_foods.append(food_data["title"])

    db.commit()
    return {"message": f"Added {len(added_foods)} sample foods", "foods": added_foods}
