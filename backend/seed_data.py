from sqlalchemy.orm import Session
from backend.database import engine, Base
from backend.models import ProductDB

# Create tables
Base.metadata.create_all(bind=engine)

def seed_database(db: Session):
    # Check if database is already seeded
    if db.query(ProductDB).first() is not None:
        return
        
    initial_products = [
        ProductDB(
            id="p1", 
            name="Silk Midnight Gown", 
            price=2450.00, 
            image_url="https://images.unsplash.com/photo-1566207274740-0f8cf6b7d5a5?q=80&w=600&auto=format&fit=crop", 
            description="Hand-stitched mulberry silk gown featuring an elegant sweeping train."
        ),
        ProductDB(
            id="p2", 
            name="Cashmere Oversized Coat", 
            price=3100.00, 
            image_url="https://images.unsplash.com/photo-1539533113208-f6df8cc8b543?q=80&w=600&auto=format&fit=crop", 
            description="Pure Mongolian cashmere overcoat with a minimalist silhouette."
        ),
        ProductDB(
            id="p3", 
            name="Leather Envelope Clutch", 
            price=850.00, 
            image_url="https://images.unsplash.com/photo-1590874103328-eac38a683ce7?q=80&w=600&auto=format&fit=crop", 
            description="Full-grain calfskin leather clutch with signature gold-plated hardware."
        ),
        ProductDB(
            id="p4", 
            name="Geometric Gold Bangle", 
            price=1200.00, 
            image_url="https://images.unsplash.com/photo-1611591437281-460bfbe1220a?q=80&w=600&auto=format&fit=crop", 
            description="18k solid gold architectural bangle designed to catch the light."
        ),
        ProductDB(
            id="p5", 
            name="Linen Tailored Trousers", 
            price=680.00, 
            image_url="https://images.unsplash.com/photo-1584865288642-42078afe6942?q=80&w=600&auto=format&fit=crop", 
            description="Breathable high-waisted linen trousers for a sophisticated summer look."
        ),
        ProductDB(
            id="p6", 
            name="Satin Stiletto Heels", 
            price=950.00, 
            image_url="https://images.unsplash.com/photo-1543163521-1bf539c55dd2?q=80&w=600&auto=format&fit=crop", 
            description="Sleek satin stilettos with a dramatic 110mm arch."
        ),
        ProductDB(
            id="p7", 
            name="Velvet Dinner Jacket", 
            price=2800.00, 
            image_url="https://images.unsplash.com/photo-1594938298603-c8148c4dae35?q=80&w=600&auto=format&fit=crop", 
            description="Rich Italian velvet dinner jacket with silk grosgrain lapels."
        ),
        ProductDB(
            id="p8", 
            name="Onyx Cufflinks", 
            price=450.00, 
            image_url="https://images.unsplash.com/photo-1605100804763-247f67b45f8e?q=80&w=600&auto=format&fit=crop", 
            description="Hand-cut black onyx cufflinks set in sterling silver."
        ),
        ProductDB(
            id="p9", 
            name="Crocodile Leather Briefcase", 
            price=5400.00, 
            image_url="https://images.unsplash.com/photo-1553062407-98eeb64c6a62?q=80&w=600&auto=format&fit=crop", 
            description="Exclusive crocodile leather briefcase with a suede interior."
        ),
        ProductDB(
            id="p10", 
            name="Silk Chiffon Scarf", 
            price=320.00, 
            image_url="https://images.unsplash.com/photo-1601924994987-69e26d50dc26?q=80&w=600&auto=format&fit=crop", 
            description="Lightweight silk chiffon scarf with a hand-painted abstract motif."
        ),
        ProductDB(
            id="p11", 
            name="Platinum Aviator Sunglasses", 
            price=890.00, 
            image_url="https://images.unsplash.com/photo-1511499767150-a48a237f0083?q=80&w=600&auto=format&fit=crop", 
            description="Timeless aviator sunglasses framed in pure platinum."
        ),
        ProductDB(
            id="p12", 
            name="Merino Wool Turtleneck", 
            price=550.00, 
            image_url="https://images.unsplash.com/photo-1583743814966-8936f5b7be1a?q=80&w=600&auto=format&fit=crop", 
            description="Ultra-fine merino wool turtleneck sweater, perfect for layering."
        )
    ]
    
    for product in initial_products:
        db.add(product)
        
    db.commit()
