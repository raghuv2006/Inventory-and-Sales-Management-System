"""Opt-in checks use a new, randomly named MySQL database and remove it afterwards."""
import os
import unittest
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from decimal import Decimal
from io import StringIO
from pathlib import Path
from threading import Barrier
from unittest.mock import patch
from uuid import uuid4

import mysql.connector

from app.cli import InventoryCLI
from app.db import get_connection
from app.models import Product
from app.repository import ProductRepository
from app.sales import SalesRepository


DATABASE = Path(__file__).resolve().parents[1] / "database"


@unittest.skipUnless(os.getenv("RUN_MYSQL_TESTS") == "1", "Set RUN_MYSQL_TESTS=1 to run")
class MySQLTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.database = "inventory_test_" + uuid4().hex
        admin = get_connection("information_schema")
        cls.addClassCleanup(admin.close)
        cursor = admin.cursor()
        cls.addClassCleanup(cursor.close)
        cursor.execute(f"CREATE DATABASE `{cls.database}` CHARACTER SET utf8mb4")
        cls.addClassCleanup(cursor.execute, f"DROP DATABASE `{cls.database}`")

    def setUp(self):
        self.db = get_connection(self.database)
        self.addCleanup(self.db.close)
        self.cursor = self.db.cursor()
        self.addCleanup(self.cursor.close)
        self.run_sql("schema.sql")
        self.cursor.execute("DELETE FROM sales")
        self.cursor.execute("DELETE FROM products")
        self.products = ProductRepository(self.cursor)
        self.sales = SalesRepository(self.db)
        self.item = self.products.create(Product(None, "Mouse", "USB", Decimal("799.00"), 20))

    def run_sql(self, filename):
        script = (DATABASE / filename).read_text(encoding="utf8")
        # Execute only the statements following USE in the isolated database.
        _, separator, statements = script.partition("USE inventario_portafolio;")
        self.assertTrue(separator)
        for sql in statements.split(";"):
            if sql.strip():
                self.cursor.execute(sql)

    def test_seeding_twice_and_reapplying_schema(self):
        self.products.delete(self.item)
        self.run_sql("seed.sql")
        self.run_sql("schema.sql")
        self.run_sql("seed.sql")
        self.assertEqual(len(self.products.list_all()), 5)
        self.assertEqual(self.products.total_inventory_value(), Decimal("244436.00"))

    def test_sales_keep_the_original_name_and_price(self):
        self.sales.record_sale(self.item, 5)
        self.products.update_details(self.item, "New mouse", "USB", Decimal("999.00"))
        self.assertEqual(self.products.search("New")[0].stock, 15)
        self.assertEqual(self.sales.recent_sales()[0][2:], ("Mouse", 5, 799, 3995))
        with self.assertRaises(mysql.connector.IntegrityError):
            self.products.delete(self.item)

    def test_sale_failure_restores_stock(self):
        self.cursor.execute("""CREATE TRIGGER fail_insert BEFORE INSERT ON sales
                               FOR EACH ROW SIGNAL SQLSTATE '45000' SET MESSAGE_TEXT='Insert failed'""")
        try:
            with self.assertRaisesRegex(mysql.connector.Error, "Insert failed"):
                self.sales.record_sale(self.item, 5)
        finally:
            self.cursor.execute("DROP TRIGGER fail_insert")
        self.assertEqual(self.products.list_all()[0].stock, 20)
        self.assertEqual(self.sales.recent_sales(), [])
        self.assertFalse(self.db.in_transaction)

    def test_low_stock_boundary_and_restock(self):
        self.sales.record_sale(self.item, 11)
        self.assertEqual(self.products.low_stock()[0].stock, 9)
        self.products.restock(self.item, 1)
        self.assertEqual(self.products.low_stock(), [])
        self.assertRaises(ValueError, self.products.restock, self.item, 2147483647)
        self.assertEqual(self.products.list_all()[0].stock, 10)

    def test_daily_totals_and_midnight(self):
        for timestamp, quantity, price in [
            ("2026-05-01 23:59:59", 1, 10),
            ("2026-05-02 00:00:00", 2, 20),
            ("2026-05-02 23:59:59", 3, 30),
            ("2026-05-03 00:00:00", 4, 40),
        ]:
            self.cursor.execute(
                """INSERT INTO sales (product_id, product_name, quantity, unit_price, sold_at)
                   VALUES (%s, 'Mouse', %s, %s, %s)""", (self.item, quantity, price, timestamp)
            )
        self.assertEqual(self.sales.daily_report(date(2026, 5, 2)), [(self.item, "Mouse", 2, 5, 130)])

    def test_two_buyers_one_unit(self):
        self.sales.record_sale(self.item, 19)
        ready = Barrier(2, timeout=10)

        def try_sale():
            with get_connection(self.database) as connection:
                ready.wait()
                try:
                    SalesRepository(connection).record_sale(self.item, 1)
                    return "sold"
                except ValueError as error:
                    return str(error)

        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(lambda _: try_sale(), range(2)))
        self.assertCountEqual(results, ["sold", "Insufficient stock. Only 0 available."])
        self.assertEqual(self.products.list_all()[0].stock, 0)
        self.assertEqual(len(self.sales.recent_sales()), 2)

    def test_menu_records_sale_and_rejects_overselling(self):
        item = str(self.item)
        inputs = ["7", item, "5", "7", item, "16", "8", "5", item, "YES", "0"]
        with patch("builtins.input", side_effect=inputs), patch("sys.stdout", new_callable=StringIO) as output:
            InventoryCLI(self.products, self.sales).run()
        text = output.getvalue()
        self.assertIn("Total 3,995.00 | Remaining 15", text)
        self.assertIn("Only 15 available", text)
        self.assertIn("Cannot delete", text)
        self.assertEqual(len(self.sales.recent_sales()), 1)
        self.assertEqual(self.products.list_all()[0].stock, 15)
