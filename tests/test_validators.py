import unittest

from app.validators import validate_category, validate_name, validate_price, validate_stock


class ValidationTests(unittest.TestCase):
    def test_trim(self):
        self.assertEqual(validate_name("  Mouse  "), "Mouse")

    def test_blank_name(self):
        self.assertRaises(ValueError, validate_name, " ")

    def test_blank_category(self):
        self.assertRaises(ValueError, validate_category, "")

    def test_free_product(self):
        self.assertEqual(validate_price("0"), 0)

    def test_negative_price(self):
        self.assertRaises(ValueError, validate_price, "-1")

    def test_invalid_prices(self):
        for value in ["NaN", "inf", "0.001", "100000000.00", "abc"]:
            self.assertRaises(ValueError, validate_price, value)

    def test_stock(self):
        self.assertEqual(validate_stock("15"), 15)

    def test_invalid_stock(self):
        for value in ["-3", "1.5", "", "2147483648"]:
            self.assertRaises(ValueError, validate_stock, value)
