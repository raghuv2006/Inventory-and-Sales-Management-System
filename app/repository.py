from .models import Product
from .validators import validate_quantity

LOW_STOCK = 10


class ProductRepository:
    def __init__(self, cursor):
        self.cursor = cursor

    def create(self, product):
        sql = "INSERT INTO products (name, category, price, stock) VALUES (%s, %s, %s, %s)"
        values = (product.name, product.category, product.price, product.stock)
        self.cursor.execute(sql, values)
        return self.cursor.lastrowid

    def list_all(self):
        self.cursor.execute("SELECT id, name, category, price, stock FROM products ORDER BY id")
        return self.read_products()

    def search(self, term):
        sql = "SELECT id, name, category, price, stock FROM products WHERE name LIKE %s ORDER BY name"
        self.cursor.execute(sql, ("%" + term.strip() + "%",))
        return self.read_products()

    def read_products(self):
        products = []
        for row in self.cursor.fetchall():
            products.append(Product(row[0], row[1], row[2], row[3], row[4]))
        return products

    def update_details(self, product_id, name, category, price):
        # Changing a price must never overwrite stock from a recent sale.
        sql = "UPDATE products SET name=%s, category=%s, price=%s WHERE id=%s"
        self.cursor.execute(sql, (name, category, price, product_id))
        return self.cursor.rowcount

    def restock(self, product_id, quantity):
        validate_quantity(quantity)
        sql = """UPDATE products SET stock = stock + %s
                 WHERE id = %s AND stock <= %s"""
        self.cursor.execute(sql, (quantity, product_id, 2147483647 - quantity))
        if self.cursor.rowcount == 0:
            raise ValueError("Product not found or stock would exceed the maximum.")

    def low_stock(self):
        sql = """SELECT id, name, category, price, stock FROM products
                 WHERE stock < %s ORDER BY stock, id"""
        self.cursor.execute(sql, (LOW_STOCK,))
        return self.read_products()

    def delete(self, product_id):
        self.cursor.execute("DELETE FROM products WHERE id=%s", (product_id,))
        return self.cursor.rowcount

    def total_inventory_value(self):
        self.cursor.execute("SELECT COALESCE(SUM(price * stock), 0) FROM products")
        return self.cursor.fetchone()[0]
