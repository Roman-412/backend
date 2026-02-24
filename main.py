from fastapi import FastAPI
from database import Base, engine
from models import *
from fastapi.middleware.cors import CORSMiddleware

# Routers
from router.food_router import router as food_router
from router.user_router import router as user_router
from router.order_router import router as order_router
from router.vendor_router import router as vendor_router
from router.order_items_router import router as order_items_router
from router.payment_router import router as payment_router
from router.cart_router import router as cart_router


app = FastAPI(title="LocalEats Food API")


# CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)
# Register Routers with Tags
app.include_router(food_router)
app.include_router(user_router)
app.include_router(order_router)
app.include_router(vendor_router)
app.include_router(order_items_router)
app.include_router(payment_router)
app.include_router(cart_router, tags=["Carts"])

@app.get("/")
def root():
    return {"message": "Backend running"}