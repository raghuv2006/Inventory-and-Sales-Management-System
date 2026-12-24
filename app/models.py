from dataclasses import dataclass

@dataclass(slots=True)
class Product:
    id: int | None
    name: str
    category: str
    price: float
    stock: int
