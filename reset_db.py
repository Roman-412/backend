from database import Base, engine, SessionLocal
from models import User, Food, Vendor, Order, OrderItem, Payment, Cart
import os

def reset_db():
    print("Dropping all tables...")
    Base.metadata.drop_all(bind=engine)
    
    print("Creating all tables...")
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        print("Populating sample foods...")
        sample_foods = [
            {
                "id": 1,
                "title": "Pongal Sambar",
                "description": "A fresh, creamy side dish made with coconut, tempering, and spices.",
                "price": 50.0,
                "image_url": "./assets/Break fast/images 1.jpg",
                "rating": 4.5,
                "distance": 1.2,
                "category": "veg",
            },
            {
                "id": 2,
                "title": "idiyappam coconut milk",
                "description": "Loaded with extra cheese, veggies, and a crispy crust.",
                "price": 45.0,
                "image_url": "./assets/Break fast/idiyappam-coconut-milk.jpg",
                "rating": 4.2,
                "distance": 0.8,
                "category": "veg",
            },
            {
                "id": 3,
                "title": "Chiken Biryani",
                "description": "Fragrant basmati rice cooked with fresh vegetables and aromatic spices.",
                "price": 120.0,
                "image_url": "./assets/Lunch/chiken Biryani.jpg",
                "rating": 4.6,
                "distance": 3.5,
                "category": "non-veg",
            },
            {
                "id": 4,
                "title": "veg pulao",
                "description": "Fragrant basmati rice cooked with fresh vegetables and aromatic spices.",
                "price": 120.0,
                "image_url": "./assets/Lunch/veg pulao.jpg",
                "rating": 4.6,
                "distance": 2.1,
                "category": "veg",
            },
            {
                "id": 5,
                "title": "Masala vada",
                "description": "A fresh, creamy side dish made with coconut, tempering, and spices.",
                "price": 40.0,
                "image_url": "./assets/Snacks/masala vada.jpg",
                "rating": 4.5,
                "distance": 1.5,
                "category": "veg",
            },
            {
                "id": 6,
                "title": "Gulab jamun",
                "description": "Loaded with extra cheese, veggies, and a crispy crust.",
                "price": 45.0,
                "image_url": "./assets/Snacks/gulab jamun.jpg",
                "rating": 4.2,
                "distance": 1.0,
                "category": "veg",
            },
            {
                "id": 7,
                "title": "Samosa",
                "description": "Fragrant basmati rice cooked with fresh vegetables and aromatic spices.",
                "price": 30.0,
                "image_url": "./assets/Snacks/samosa.jpg",
                "rating": 4.6,
                "distance": 0.5,
                "category": "veg",
            },
            {
                "id": 8,
                "title": "payasam",
                "description": "Fragrant basmati rice cooked with fresh vegetables and aromatic spices.",
                "price": 60.0,
                "image_url": "./assets/Snacks/payasam.jpeg",
                "rating": 4.6,
                "distance": 1.2,
                "category": "veg",
            },
            {
                "id": 9,
                "title": "Chicken noodles",
                "description": "A fresh, creamy side dish made with coconut, tempering, and spices.",
                "price": 120.0,
                "image_url": "./assets/Dinner/chicken noodles.jpg",
                "rating": 4.5,
                "distance": 2.5,
                "category": "non-veg",
            },
            {
                "id": 10,
                "title": "Chicken shawarma",
                "description": "Loaded with extra cheese, veggies, and a crispy crust.",
                "price": 90.0,
                "image_url": "./assets/Dinner/Chicken-Shawarma-Recipe.jpg",
                "rating": 4.2,
                "distance": 3.0,
                "category": "non-veg",
            },
            {
                "id": 11,
                "title": "Masala Dosa",
                "description": "Fragrant basmati rice cooked with fresh vegetables and aromatic spices.",
                "price": 100.0,
                "image_url": "./assets/Dinner/masala dosa.jpg",
                "rating": 4.6,
                "distance": 1.8,
                "category": "veg",
            },
            {
                "id": 12,
                "title": "Chicken Rice",
                "description": "Fragrant basmati rice cooked with fresh vegetables and aromatic spices.",
                "price": 120.0,
                "image_url": "./assets/Dinner/chicken rice.jpg",
                "rating": 4.6,
                "distance": 2.2,
                "category": "non-veg",
            },
            {
                "id": 13,
                "title": "Butter chicken naan",
                "description": "Fragrant basmati rice cooked with fresh vegetables and aromatic spices.",
                "price": 120.0,
                "image_url": "./assets/Dinner/easy-butter-chicken-naan.jpg",
                "rating": 4.6,
                "distance": 3.5,
                "category": "non-veg",
            },
            {
                "id": 14,
                "title": "Parotta",
                "description": "Fragrant basmati rice cooked with fresh vegetables and aromatic spices.",
                "price": 30.0,
                "image_url": "./assets/Dinner/parotta.jpg",
                "rating": 4.6,
                "distance": 1.0,
                "category": "veg",
            },
            {
                "id": 15,
                "title": "pani puri",
                "description": "Fragrant basmati rice cooked with fresh vegetables and aromatic spices.",
                "price": 30.0,
                "image_url": "./assets/Snacks/pani puri.jpg",
                "rating": 4.6,
                "distance": 0.8,
                "category": "veg",
            },
            {
                "id": 16,
                "title": "Kichidi",
                "description": "Delicious and healthy vegetable kichadi.",
                "price": 50.0,
                "image_url": "./assets/Break fast/kichadi.webp",
                "rating": 4.5,
                "distance": 1.1,
                "category": "veg",
            },
            {
                "id": 17,
                "title": "Apeam",
                "description": "Soft and fluffy Appam, a Kerala specialty.",
                "price": 50.0,
                "image_url": "./assets/Break fast/maxresdefault.jpg",
                "rating": 4.5,
                "distance": 0.9,
                "category": "veg",
            },
            {
                "id": 18,
                "title": "Poori Masala",
                "description": "Golden fried Poori with potato masala.",
                "price": 50.0,
                "image_url": "./assets/Break fast/poori-masala-recipe-480x270.jpg",
                "rating": 4.5,
                "distance": 1.3,
                "category": "veg",
            },
            {
                "id": 19,
                "title": "Chappathi Vegetable Kurma",
                "description": "Soft chappathi served with Mixed Vegetable Kurma.",
                "price": 50.0,
                "image_url": "./assets/Break fast/Mixed Vegetable Kurma - Madras Style.jpg",
                "rating": 4.5,
                "distance": 1.4,
                "category": "veg",
            },
            {
                "id": 20,
                "title": "Fish Gravy",
                "description": "Delicious Fish Gravy cooked Tamil style.",
                "price": 100.0,
                "image_url": "./assets/Lunch/fish image.jpg",
                "rating": 4.5,
                "distance": 2.8,
                "category": "non-veg",
            },
            {
                "id": 21,
                "title": "Kadamba Sambar",
                "description": "Traditional South Indian lunch with mixed vegetables.",
                "price": 60.0,
                "image_url": "./assets/Lunch/Kadamba-Sambar.jpg",
                "rating": 4.5,
                "distance": 1.6,
                "category": "veg",
            },
            {
                "id": 22,
                "title": "Mutton Biryani",
                "description": "Rich and meaty Mutton Biryani with aromatic spices.",
                "price": 150.0,
                "image_url": "./assets/Lunch/mutton Biryani.jpg",
                "rating": 4.5,
                "distance": 4.0,
                "category": "non-veg",
            },
            {
                "id": 23,
                "title": "Vatha Kuzhambu",
                "description": "Tangy and spicy Vatha Kuzhambu, a Tamil specialty.",
                "price": 50.0,
                "image_url": "./assets/Lunch/Vatha Kuzhambu Recipe.JPG",
                "rating": 4.5,
                "distance": 1.7,
                "category": "veg",
            },
            {
                "id": 24,
                "title": "Valaikai Bajji",
                "description": "Crispy Plantain Fritters served hot.",
                "price": 50.0,
                "image_url": "./assets/Snacks/valaikai Bajji.jpg",
                "rating": 4.5,
                "distance": 0.6,
                "category": "veg",
            },
        ]

        for food_data in sample_foods:
            food = Food(**food_data)
            db.add(food)
        
        db.commit()
        print(f"Successfully added {len(sample_foods)} sample foods.")
        
    except Exception as e:
        print(f"Error: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    reset_db()
