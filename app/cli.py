from datetime import date

from mysql.connector import IntegrityError

from .models import Product
from .repository import LOW_STOCK
from .validators import validate_category, validate_name, validate_price, validate_stock


class InventoryCLI:
    def __init__(self, repository, sales):
        self.repository = repository
        self.sales = sales

    def run(self):
        while True:
            print("\nINVENTORY AND SALES")
            print(" 1. List products     2. Search products   3. Add product")
            print(" 4. Edit details      5. Delete product    6. Inventory value")
            print(" 7. Record sale       8. Recent sales      9. Daily sales report")
            print(f"10. Restock          11. Stock below {LOW_STOCK}    0. Exit")
            choice = input("Choose an option: ").strip()
            try:
                if choice == "1":
                    self.print_products(self.repository.list_all())
                elif choice == "2":
                    self.print_products(self.repository.search(input("Product name: ")))
                elif choice == "3":
                    name, category, price = self.read_details()
                    stock = validate_stock(input("Units in stock: "))
                    product = Product(None, name, category, price, stock)
                    print("Created product", self.repository.create(product))
                elif choice == "4":
                    product_id = self.read_id()
                    count = self.repository.update_details(product_id, *self.read_details())
                    print("Product updated." if count else "No change. Check the ID and values.")
                elif choice == "5":
                    self.delete_product()
                elif choice == "6":
                    print(f"Inventory at selling prices = {self.repository.total_inventory_value():,.2f}")
                elif choice == "7":
                    self.sell()
                elif choice == "8":
                    self.show_sales()
                elif choice == "9":
                    self.show_report()
                elif choice == "10":
                    self.repository.restock(self.read_id(), int(input("Units received: ")))
                    print("Stock added.")
                elif choice == "11":
                    self.print_products(self.repository.low_stock())
                elif choice == "0":
                    break
                else:
                    print("Choose a number from 0 to 11.")
            except ValueError as error:
                print(error)

    def read_id(self):
        product_id = int(input("Product ID: "))
        if not 1 <= product_id <= 2147483647:
            raise ValueError("Enter a valid positive product ID.")
        return product_id

    def read_details(self):
        name = validate_name(input("Name: "))
        category = validate_category(input("Category: "))
        price = validate_price(input("Unit price: "))
        return name, category, price

    def delete_product(self):
        product_id = self.read_id()
        if input("Type YES to delete: ").strip() != "YES":
            return
        try:
            count = self.repository.delete(product_id)
            print("Deleted." if count else "Product not found.")
        except IntegrityError as error:
            if error.errno != 1451:
                raise
            print("Cannot delete a product with sales history.")

    def sell(self):
        product_id = self.read_id()
        quantity = int(input("Units sold: "))
        sale_id, name, total, remaining = self.sales.record_sale(product_id, quantity)
        print(f"Sale #{sale_id} | {name} x {quantity} | Total {total:,.2f} | Remaining {remaining}")
        if remaining < LOW_STOCK:
            print("Out of stock." if remaining == 0 else "Low stock. Consider restocking.")

    def show_sales(self):
        rows = self.sales.recent_sales()
        if not rows:
            print("No sales recorded.")
            return
        print("Sale ID | Sold at | Product | Units | Unit price | Total")
        for sale_id, sold_at, name, units, price, total in rows:
            print(f"{sale_id} | {sold_at} | {name} | {units} | {price:,.2f} | {total:,.2f}")

    def show_report(self):
        day = date.fromisoformat(input("Sales date (YYYY-MM-DD): ").strip())
        rows = self.sales.daily_report(day)
        if not rows:
            print("No sales for this date.")
            return
        print("Product ID | Current name | Sales | Units | Revenue")
        revenue = 0
        for product_id, name, count, units, amount in rows:
            print(f"{product_id} | {name} | {count} | {units} | {amount:,.2f}")
            revenue += amount
        print(f"Total revenue on {day} = {revenue:,.2f}")

    def print_products(self, products):
        if not products:
            print("No products found.")
            return
        print("ID | Name | Category | Price | Stock")
        for item in products:
            print(f"{item.id} | {item.name} | {item.category} | {item.price:.2f} | {item.stock}")
