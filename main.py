from fastapi import FastAPI, Request
from mockData import products
from dtos import ProductDTO

app = FastAPI(title="FastAPI Application", description="This is a sample FastAPI application", version="1.0.0")

# @app.get("/")
# def home():
#     return "Welcome to the FastAPI application!"

# @app.get("/products")
# def get_products():
#     return products

# ##Path Params ----------------------------------------------------

# @app.get("/products/{product_id}")
# def get_product(product_id: int):
#     for product in products:
#         if product["id"] == product_id:
#             return product
#     return {"error": "Product not found"}

# ## Query Params ----------------------------------------------------

# # @app.get("/greet")
# # def greet_user(name: str, age: int):
# #     return {"message": f"Hello, {name}!, your Age is {age}"}

# @app.get("/greet")
# def greet_user(request: Request):
#     name = request.query_params.get("name", "Guest")
#     age = request.query_params.get("age", "unknown")
#     # name = dict(request.query_params).get("name", "Guest")
#     # age = dict(request.query_params).get("age", "unknown")
#     return {"message": f"Hello, {name}!, your Age is {age}"}


# ## Different Types of HTTP Methods ----------------------------------------------------

# #pydantic model

# @app.post("/product")
# def create_product(product: ProductDTO):
#     products.append(product.model_dump())
#     return {"message": "Product created successfully", "product": product.model_dump()}

# @app.put("/product/{product_id}")
# def update_product(data: ProductDTO, product_id: int):
#     for i, product in enumerate(products):
#         if product["id"] == product_id:
#             products[i].update(data.model_dump())
#             return {"message": "Product updated successfully", "product": products[i]}
#     return {"error": "Product not found"}

# @app.delete("/product/{product_id}")
# def delete_product(product_id: int):
#     for i, product in enumerate(products):
#         if product["id"] == product_id:
#             products.pop(i)
#             return {"message": "Product deleted successfully"}
#     return {"error": "Product not found"}