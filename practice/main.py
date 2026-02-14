from fastapi import FastAPI
from models import Product   # ✅ correct import

app = FastAPI()

products = [
    Product(1, "Phone", "Budget phone", 99.0, 10),
    Product(2, "Laptop", "Gaming Laptop", 6999.0, 6)
]

@app.get("/")
def home():
    return {"message": "FastAPI is working 🚀"}

@app.get("/products")
def get_all_products():
    return [p.__dict__ for p in products]
