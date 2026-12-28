from .assistant import ask
from .models import Product
from .validators import validate_name, validate_category, validate_price, validate_stock


class InventoryCLI:
    def __init__(self, repository):
        self.repository = repository

    def run(self):
        while True:
            print("\nINVENTORY AND PRODUCT SUPPORT")
            print("1. List products    2. Search products    3. Add product")
            print("4. Edit product     5. Delete product     6. Inventory value")
            print("7. Ask support      0. Exit")
            choice = input("Choose an option: ").strip()
            try:
                if choice == "1":
                    self.print_products(self.repository.list_all())
                elif choice == "2":
                    term = input("Product name: ")
                    self.print_products(self.repository.search(term))
                elif choice == "3":
                    product = self.read_product()
                    new_id = self.repository.create(product)
                    print("Created product", new_id)
                elif choice == "4":
                    product_id = int(input("Product ID: "))
                    count = self.repository.update(self.read_product(product_id))
                    print("Product updated." if count else "No change. Check the ID and values.")
                elif choice == "5":
                    product_id = int(input("Product ID: "))
                    if input("Type YES to delete: ").strip() == "YES":
                        count = self.repository.delete(product_id)
                        print("Deleted." if count else "Product not found.")
                elif choice == "6":
                    print(f"Total inventory value = {self.repository.total_inventory_value():,.2f}")
                elif choice == "7":
                    ask(self.repository.list_all())
                elif choice == "0":
                    break
                else:
                    print("Choose a number from 0 to 7.")
            except (ValueError, OSError) as error:
                print(error)

    def read_product(self, product_id=None):
        name = validate_name(input("Name: "))
        category = validate_category(input("Category: "))
        price = validate_price(input("Unit price: "))
        stock = validate_stock(input("Units in stock: "))
        return Product(product_id, name, category, price, stock)

    def print_products(self, products):
        if not products:
            print("No products found.")
            return
        print("ID | Name | Category | Price | Stock")
        for item in products:
            print(f"{item.id} | {item.name} | {item.category} | {item.price:.2f} | {item.stock}")
