from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn

app = FastAPI(title="MyApp", version="1.0.0")

# Allow frontend (React/Next etc) to talk to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # tighten this in prod, list specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --- Models ---
# Pydantic models = request/response schema + automatic validation
class Item(BaseModel):
    name: str
    price: float
    is_available: bool = True  # default value


# --- Dependency Injection ---
# FastAPI calls this automatically when a route declares it via Depends()
def get_db():
    # swap this out for your actual db session (SQLAlchemy, Tortoise, etc)
    db = None  # db = SessionLocal()
    try:
        yield db
    finally:
        pass  # db.close()


# --- Routes ---
@app.get("/")
def root():
    return {"message": "alive"}


@app.get("/items/{item_id}")
def get_item(item_id: int, db=Depends(get_db)):
    # path param typed as int — FastAPI validates and 422s if wrong type
    if item_id != 1:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Item not found"
        )
    return {"id": item_id, "name": "sample"}


@app.post("/items", status_code=status.HTTP_201_CREATED)
def create_item(item: Item, db=Depends(get_db)):
    # item is already validated by pydantic at this point
    return {"created": item}


# --- Entry point ---
if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
    # reload=True is dev only, kills performance
