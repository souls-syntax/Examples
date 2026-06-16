from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from fastapi import Depends
import os

# --- DB URL ---
# format: postgresql://user:password@host:port/dbname
DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql://postgres:password@localhost:5432/mydb"
)

# --- SQLAlchemy setup ---
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
# autocommit=False —> you control when to commit, safer
# autoflush=False —> won't auto-sync before every query

Base = declarative_base()


# --- Models ---
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, nullable=False)
    name = Column(String)


# --- Create tables ---
Base.metadata.create_all(bind=engine)


# --- Dependency ---
def get_db():
    db = SessionLocal()
    try:
        yield db  # fastapi injects this into your route
    finally:
        db.close()  # always close, even on exception


# --- App ---
app = FastAPI(title="MyApp")


@app.get("/")
def root():
    return {"message": "alive"}


@app.get("/users/{user_id}")
def get_user(user_id: int, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@app.post("/users")
def create_user(email: str, name: str, db: Session = Depends(get_db)):
    user = User(email=email, name=name)
    db.add(user)
    db.commit()  # write to db
    db.refresh(user)  # reload from db to get generated id etc
    return user
