from pydantic import BaseModel

class ProductDTO(BaseModel):
    id: int
    name: str
    price: float = 0.0
    count: int = 0