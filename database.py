from dotenv import load_dotenv
import os
from sqlalchemy import create_engine #database connection engine
from sqlalchemy.orm import sessionmaker,declarative_base
load_dotenv()

engine = create_engine(os.getenv("DATABASE_URL")) 

SessionLocal = sessionmaker(autocommit=False, autoflush=True, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

