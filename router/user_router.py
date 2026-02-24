from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db,SessionLocal
from models.user_model import User
from passlib.context import CryptContext
from schemas.user_schema import UserCreate, User as UserSchema,LoginResponse

router = APIRouter(prefix="/users")

@router.post("/", response_model=UserSchema)
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    new_user = User(
        name=user.name,
        password=hashing(user.password)
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user
pwd_context = CryptContext(schemes=["argon2"], deprecated="auto")



def hashing(password: str):
     return pwd_context.hash(password)



def verification(plain_password: str, hashed_password: str):
         return pwd_context.verify(plain_password, hashed_password)



@router.get("/", response_model=list[UserSchema])
def get_users(db: Session = Depends(get_db)):
    return db.query(User).all()



@router.get("/{user_id}", response_model=UserSchema)
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.put("/{user_id}", response_model=UserSchema)
def update_user(user_id: int, user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.id == user_id).first()
    if not db_user:
        raise HTTPException(status_code=404, detail="User not found")

    db_user.name = user.name
    db_user.password = hashing(user.password)

    db.commit()
    db.refresh(db_user)
    return db_user


@router.delete("/{user_id}")
def delete_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    db.delete(user)
    db.commit()
    return {"message": "User deleted successfully"}

@router.post("/login", response_model=LoginResponse)
def login(user: UserCreate, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.name == user.name).first()
    if not db_user or not verification(user.password, db_user.password):
        raise HTTPException(status_code=400, detail="Invalid username or password")
    return {"message": "Login successful", "user_id": db_user.id}
