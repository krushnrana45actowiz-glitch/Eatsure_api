from pydantic import BaseModel
from typing import List, Optional


class ProductItem(BaseModel):
    brand_name: str
    product_name: str
    image_url: str
    small_description: str

    rating: Optional[float]
    price: Optional[int]

    calories: Optional[str]
    protein: Optional[str]
    fats: Optional[str]


class CollectionSchema(BaseModel):
    collection_name: str
    products: List[ProductItem]