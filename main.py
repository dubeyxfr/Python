# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# from typing import List

# app = FastAPI()

# class Product(BaseModel):
#     id: int
#     name: str
#     description: str
#     price: float
#     quantity: int

# # Fake Database (List)

# products: List[Product] = [
#     Product(id=1, name="Phone", description="A smartphone", price=699.99, quantity=50),
#     Product(id=2, name="Laptop", description="A powerful laptop", price=999.99, quantity=30),
#     Product(id=3, name="Pen", description="A blue ink pen", price=1.99, quantity=100),
#     Product(id=4, name="Table", description="A wooden table", price=199.99, quantity=20),
# ]


# @app.get("/")
# def home():
#     return {"message": "FastAPI is working 🚀"}


# @app.get("/products", response_model=List[Product])
# def get_all_products():
#     return products

# @app.get("/product/{id}", response_model=Product)
# def get_product_by_id(id: int):
#     for product in products:
#         if product.id == id:
#             return product
#     raise HTTPException(status_code=404, detail="Product not found")



# @app.post("/products", response_model=Product)
# def add_product(product: Product):
#     products.append(product)
#     return product


# #put use for the UPdate
# @app.put("/product/{id}", response_model=Product)
# def update_product(id: int, updated_product: Product):
#     for i in range(len(products)):
#         if products[i].id == id:
#             products[i] = updated_product
#             return updated_product
#     raise HTTPException(status_code=404, detail="Product not found")


# @app.delete("/product/{id}")
# def delete_product(id: int):
#     for i in range(len(products)):
#         if products[i].id == id:
#             del products[i]
#             return {"message": "Product deleted successfully"}
#     raise HTTPException(status_code=404, detail="Product not found")

from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import engine, SessionLocal
import models
from database import connect_db, disconnect_db

models.Base.metadata.create_all(bind=engine)

app = FastAPI()



# Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.on_event("startup")
def startup():
    connect_db()


@app.on_event("shutdown")
def shutdown():
    disconnect_db()        


@app.post("/users")
def create_user(name: str, email: str, db: Session = Depends(get_db)):
    new_user = models.User(name=name, email=email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user


@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    return db.query(models.User).all()
