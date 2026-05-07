from sqlalchemy import Column, Integer, String, Float, Text
from backend.database import Base

class ProductDB(Base):
    __tablename__ = "products"

    id = Column(String(50), primary_key=True, index=True)
    name = Column(String(255), index=True)
    price = Column(Float)
    image_url = Column(Text)
    description = Column(Text)
