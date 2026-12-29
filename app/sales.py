from .validators import validate_quantity


class SalesRepository:
    def __init__(self, connection):
        self.connection = connection

    def record_sale(self, product_id, quantity):
        validate_quantity(quantity)
        self.connection.start_transaction()
        try:
            with self.connection.cursor() as cursor:
                # Hold the product row until both changes have been saved.
                cursor.execute(
                    "SELECT name, price, stock FROM products WHERE id = %s FOR UPDATE",
                    (product_id,),
                )
                product = cursor.fetchone()
                if product is None:
                    raise ValueError("Product not found.")
                name, price, stock = product
                if quantity > stock:
                    raise ValueError(f"Insufficient stock. Only {stock} available.")

                cursor.execute(
                    "UPDATE products SET stock = stock - %s WHERE id = %s",
                    (quantity, product_id),
                )
                cursor.execute(
                    """INSERT INTO sales (product_id, product_name, quantity, unit_price)
                       VALUES (%s, %s, %s, %s)""",
                    (product_id, name, quantity, price),
                )
                sale_id = cursor.lastrowid
            self.connection.commit()
        except Exception:
            self.connection.rollback()
            raise
        return sale_id, name, price * quantity, stock - quantity

    def recent_sales(self):
        with self.connection.cursor() as cursor:
            cursor.execute(
                """SELECT id, sold_at, product_name, quantity, unit_price, quantity * unit_price
                   FROM sales ORDER BY sold_at DESC, id DESC LIMIT 20"""
            )
            return cursor.fetchall()

    def daily_report(self, day):
        with self.connection.cursor() as cursor:
            cursor.execute(
                """SELECT p.id, p.name, COUNT(*), SUM(s.quantity), SUM(s.quantity * s.unit_price)
                   FROM sales AS s JOIN products AS p ON p.id = s.product_id
                   WHERE s.sold_at >= %s AND s.sold_at < DATE_ADD(%s, INTERVAL 1 DAY)
                   GROUP BY p.id, p.name ORDER BY SUM(s.quantity) DESC, p.id""",
                (day, day),
            )
            return cursor.fetchall()
