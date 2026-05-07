import asyncio
import os
from fastapi import FastAPI, HTTPException, Depends
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List
from backend.agent_logic import ConciergeAgent
from backend.database import get_db, engine
from backend.models import Base
from backend.seed_data import seed_database

app = FastAPI(title="Aura Luxury Ecosystem API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create tables and seed data on startup
Base.metadata.create_all(bind=engine)
from backend.database import SessionLocal
db_session = SessionLocal()
seed_database(db_session)
db_session.close()

agent = ConciergeAgent()

class Product(BaseModel):
    id: str
    name: str
    price: float
    image_url: str
    description: str

class ChatRequest(BaseModel):
    user_message: str

class ChatResponse(BaseModel):
    agent_response: str

class ContactRequest(BaseModel):
    name: str
    email: str
    message: str

class CartItem(BaseModel):
    id: str
    quantity: int

class CheckoutRequest(BaseModel):
    cart: List[CartItem]
    payment_token: str

@app.get("/products", response_model=List[Product])
async def get_products(db: Session = Depends(get_db)):
    from backend.models import ProductDB
    products = db.query(ProductDB).all()
    # Map SQLAlchemy models to Pydantic models
    return [
        Product(
            id=p.id,
            name=p.name,
            price=p.price,
            image_url=p.image_url,
            description=p.description
        ) for p in products
    ]

@app.post("/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    response = agent.respond(request.user_message)
    return ChatResponse(agent_response=response)

@app.post("/contact")
async def contact(request: ContactRequest):
    if not request.name or not request.email or not request.message:
        raise HTTPException(status_code=400, detail="Missing fields")
    return {"status": "success", "message": "Thank you for reaching out. An Aura representative will contact you shortly."}

@app.post("/checkout")
async def checkout(request: CheckoutRequest):
    await asyncio.sleep(2) # Simulate processing
    if not request.payment_token:
        raise HTTPException(status_code=400, detail="Payment token required")
    import uuid
    tx_id = f"TX-{uuid.uuid4().hex[:8].upper()}"
    return {
        "status": "success",
        "transaction_id": tx_id,
        "message": "Payment verified and order placed."
    }

base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
frontend_dir = os.path.join(base_dir, "frontend")

if os.path.exists(frontend_dir):
    app.mount("/", StaticFiles(directory=frontend_dir, html=True), name="frontend")
