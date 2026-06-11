from sqlalchemy import Column, Integer, String, Float, Text
from database import Base

class Product(Base):
    __tablename__ = "products"

    id = Column(Integer, primary_key=True, index=True)

    collection_name = Column(String(500))
    brand_name = Column(String(500))
    product_name = Column(String(500))

    image_url = Column(Text)
    small_description = Column(Text)

    rating = Column(Float)
    price = Column(Integer)

    calories = Column(String(100), nullable=True)
    protein = Column(String(100), nullable=True)
    fats = Column(String(100), nullable=True)