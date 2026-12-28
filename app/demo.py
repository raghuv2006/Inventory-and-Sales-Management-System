"""Try one question without installing MySQL. These two rows are fictional."""
from .assistant import ask
from .models import Product

if __name__ == "__main__":
    products = [
        Product(1, "Wireless Mouse", "Accessories", 799, 20),
        Product(2, "Mechanical Keyboard", "Accessories", 2499, 12),
    ]
    print("Read-only demo with two sample products. No database connection.")
    print("Try: How many wireless mice are in stock and what is the warranty?")
    ask(products, "Demo")
