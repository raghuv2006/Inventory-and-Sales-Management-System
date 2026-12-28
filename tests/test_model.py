import unittest

from app.models import Product


class ProductTests(unittest.TestCase):
    def test_product(self):
        item = Product(None, "Mouse", "Accessories", 799, 20)
        self.assertEqual(item.name, "Mouse")
        self.assertEqual(item.stock, 20)
