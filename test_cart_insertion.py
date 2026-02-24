from database import SessionLocal, engine
from models import User, Cart
import sys

def test_insertion():
    try:
        print("Connecting to database...")
        db = SessionLocal()
        print("Connected.")
        
        # Check if any user exists
        user = db.query(User).first()
        if not user:
            print("No users found in database. Cannot test cart insertion.")
            return

        print(f"Found user: {user.username} (ID: {user.id})")
        
        # Try to create a dummy cart
        print("Attempting to create a test cart...")
        test_cart = Cart(
            user_id=user.id,
            delivery_type="home",
            delivery_charge=30,
            subtotal=0,
            total_amount=30
        )
        db.add(test_cart)
        db.commit()
        print(f"Success! Test cart created with ID: {test_cart.id}")
        
        # Cleanup
        db.delete(test_cart)
        db.commit()
        print("Test cart deleted. Cleanup complete.")
        
    except Exception as e:
        print(f"Error during test: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    test_insertion()
