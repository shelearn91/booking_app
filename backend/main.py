from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
import models, schemas, database, crud, auth
from fastapi.middleware.cors import CORSMiddleware

models.Base.metadata.create_all(bind=database.engine)
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://127.0.0.1:5500"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)




def get_db():
    db = database.SessionLocal()
    with database.SessionLocal() as db:
        if not db.query(models.Product).first():
            db.add(models.Product(name="Laptop", price=49999, description="Fast laptop"))
            db.add(models.Product(name="Phone", price=19999, description="Smartphone"))
            db.commit()
    try:
        yield db
    finally:
        db.close()

@app.post("/signup")
def signup(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = crud.get_user_by_username(db, user.username)
    if db_user:
        raise HTTPException(status_code=400, detail="User exists")
    return crud.create_user(db, user.username, user.password)

@app.get("/products", response_model=list[schemas.ProductOut])
def get_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

@app.post("/cart")
def add_to_cart(item: schemas.CartItemCreate, db: Session = Depends(get_db)):
    # hardcoded user ID for demo
    return crud.add_cart_item(db, user_id=1, product_id=item.product_id, quantity=item.quantity)
