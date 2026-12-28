import unittest

from app.assistant import make_prompt, retrieve
from app.models import Product


class SupportTests(unittest.TestCase):
    def setUp(self):
        self.mouse = Product(1, "Wireless Mouse", "Accessories", 799, 20)
        self.items = [self.mouse, Product(2, "1TB SSD", "Storage", 5499, 10)]

    def test_stock_and_warranty(self):
        facts = retrieve("How many wireless mice are left? What is the warranty?", self.items)
        self.assertIn("20 units", facts[0])
        self.assertIn("[warranty.txt]", facts[1])
        self.assertIn("12-month", facts[1])

    def test_stock_change(self):
        self.mouse.stock = 0
        self.assertIn("0 units", retrieve("mouse stock", self.items)[0])

    def test_price(self):
        self.assertIn("5499.00", retrieve("SSD price?", self.items)[0])

    def test_existing_catalogue(self):
        self.mouse.name = "Mouse inalámbrico"
        self.assertIn("20 units", retrieve("wireless mouse stock", self.items)[0])

    def test_new_product(self):
        item = Product(3, "Blue Speaker", "Audio", 200, 4)
        self.assertIn("4 units", retrieve("BLUE SPEAKER stock?", [item])[0])

    def test_policy_sources(self):
        for query, topic in [("money back", "refunds"), ("send back", "returns"), ("shipping", "delivery")]:
            self.assertIn("[" + topic + ".txt]", retrieve(query, [])[0])

    def test_unknown(self):
        self.assertIn("No matching", retrieve("Who is the supplier?", self.items)[0])

    def test_ambiguous_or_missing_product(self):
        for question in ["How many are available?", "SSD and mouse stock?", "Laptop price?"]:
            self.assertIn("specify", retrieve(question, self.items)[0])

    def test_cannot_change_stock(self):
        self.assertIn("read-only", retrieve("Delete mouse stock", self.items)[0])
        self.assertEqual(self.mouse.stock, 20)

    def test_prompt_excludes_other_products(self):
        query = "Mouse price and warranty?"
        prompt = make_prompt(query, retrieve(query, self.items))
        self.assertIn("799.00", prompt)
        self.assertIn("[warranty.txt]", prompt)
        self.assertNotIn("SSD", prompt)
