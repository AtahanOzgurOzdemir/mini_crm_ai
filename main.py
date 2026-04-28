from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import Customer
from recommendation import calculate_score

app = FastAPI()

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {"message": "API çalışıyor"}
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/customers")
def create_customer(name: str, email: str, total_spent: float, purchase_count: int, db: Session = Depends(get_db)):
    customer = Customer(
        name=name,
        email=email,
        total_spent=total_spent,
        purchase_count=purchase_count
    )
    db.add(customer)
    db.commit()
    db.refresh(customer)
    return customer

@app.get("/customers")
def get_customers(db: Session = Depends(get_db)):
    return db.query(Customer).all()

@app.get("/top-customers")
def top_customers(db: Session = Depends(get_db)):
    customers = db.query(Customer).all()
    scored = [(c, calculate_score(c)) for c in customers]
    scored.sort(key=lambda x: x[1], reverse=True)
    return [{"name": c.name, "score": s} for c, s in scored]