from fastapi import FastAPI, Request
from mockData import products

app = FastAPI()

@app.get("/")
def home():
    return "Welcome to the FastAPI application!"

@app.get("/products")
def get_products():
    return products

##Path Params ----------------------------------------------------

@app.get("/products/{product_id}")
def get_product(product_id: int):
    for product in products:
        if product["id"] == product_id:
            return product
    return {"error": "Product not found"}

## Query Params ----------------------------------------------------

# @app.get("/greet")
# def greet_user(name: str, age: int):
#     return {"message": f"Hello, {name}!, your Age is {age}"}

@app.get("/greet")
def greet_user(request: Request):
    name = request.query_params.get("name", "Guest")
    age = request.query_params.get("age", "unknown")
    # name = dict(request.query_params).get("name", "Guest")
    # age = dict(request.query_params).get("age", "unknown")
    return {"message": f"Hello, {name}!, your Age is {age}"}