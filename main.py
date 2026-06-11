
from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from database import SessionLocal, engine
from models import Base, Product

import json

app = FastAPI()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

Base.metadata.create_all(bind=engine)

@app.get("/products/{product_id}")
def get_product(product_id: int, db: Session = Depends(get_db)):

    product = db.query(Product).filter(Product.id == product_id).first()

    return product

@app.post("/import-json/")
def import_json(db: Session = Depends(get_db)):

    with open("all_brands_products.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    products_to_save = []

    for collection in data:

        collection_name = collection.get("collection_name")

        for item in collection.get("products", []):
        #      existing_product = db.query(Product).filter(
        #     Product.product_name == item.get("product_name")
        # ).first()

        # if existing_product:
        #     continue
        
            new_product = Product(
                collection_name=collection_name,

                brand_name=item.get("brand_name"),
                product_name=item.get("product_name"),
                image_url=item.get("image_url"),
                small_description=item.get("small_description"),

                rating=item.get("rating"),
                price=item.get("price"),

                calories=item.get("calories"),
                protein=item.get("protein"),
                fats=item.get("fats")
            )

            products_to_save.append(new_product)

    db.bulk_save_objects(products_to_save)
    db.commit()

    return {
        "message": "JSON imported successfully",
        "total_saved": len(products_to_save)
    }