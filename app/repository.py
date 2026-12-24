from contextlib import closing
from .db import get_connection
from .models import Product

class ProductRepository:
    def create(self, product: Product) -> int:
        sql = 'INSERT INTO products (name, category, price, stock) VALUES (%s, %s, %s, %s)'
        with closing(get_connection()) as connection:
            with closing(connection.cursor()) as cursor:
                cursor.execute(sql, (product.name, product.category, product.price, product.stock))
                connection.commit()
                return cursor.lastrowid

    def list_all(self) -> list[Product]:
        sql = 'SELECT id, name, category, price, stock FROM products ORDER BY id'
        with closing(get_connection()) as connection:
            with closing(connection.cursor()) as cursor:
                cursor.execute(sql)
                return [Product(r[0], r[1], r[2], float(r[3]), r[4]) for r in cursor.fetchall()]

    def search(self, term: str) -> list[Product]:
        sql = 'SELECT id, name, category, price, stock FROM products WHERE name LIKE %s ORDER BY name'
        with closing(get_connection()) as connection:
            with closing(connection.cursor()) as cursor:
                cursor.execute(sql, (f'%{term.strip()}%',))
                return [Product(r[0], r[1], r[2], float(r[3]), r[4]) for r in cursor.fetchall()]

    def update(self, product: Product) -> None:
        sql = 'UPDATE products SET name=%s, category=%s, price=%s, stock=%s WHERE id=%s'
        with closing(get_connection()) as connection:
            with closing(connection.cursor()) as cursor:
                cursor.execute(sql, (product.name, product.category, product.price, product.stock, product.id))
                connection.commit()

    def delete(self, product_id: int) -> None:
        with closing(get_connection()) as connection:
            with closing(connection.cursor()) as cursor:
                cursor.execute('DELETE FROM products WHERE id=%s', (product_id,))
                connection.commit()

    def total_inventory_value(self) -> float:
        with closing(get_connection()) as connection:
            with closing(connection.cursor()) as cursor:
                cursor.execute('SELECT COALESCE(SUM(price * stock), 0) FROM products')
                return float(cursor.fetchone()[0])
