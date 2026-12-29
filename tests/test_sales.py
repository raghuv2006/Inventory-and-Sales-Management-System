import unittest
from decimal import Decimal
from unittest.mock import MagicMock

from app.sales import SalesRepository


class SalesTests(unittest.TestCase):
    def setUp(self):
        self.connection = MagicMock()
        self.cursor = self.connection.cursor.return_value.__enter__.return_value
        self.cursor.fetchone.return_value = ("Cable", Decimal("19.95"), 5)
        self.cursor.lastrowid = 12
        self.sales = SalesRepository(self.connection)

    def test_exact_total_and_remaining_stock(self):
        result = self.sales.record_sale(4, 3)
        self.assertEqual(result, (12, "Cable", Decimal("59.85"), 2))
        self.connection.commit.assert_called_once()
        self.connection.rollback.assert_not_called()

    def test_invalid_quantities_never_start_a_transaction(self):
        for quantity in (0, -1, 1.5, True, "1", 2147483648):
            self.assertRaises(ValueError, self.sales.record_sale, 4, quantity)
        self.connection.start_transaction.assert_not_called()

    def test_missing_product(self):
        self.cursor.fetchone.return_value = None
        with self.assertRaisesRegex(ValueError, "Product not found"):
            self.sales.record_sale(20, 1)
        self.connection.rollback.assert_called_once()

    def test_overselling_stops_before_any_write(self):
        with self.assertRaisesRegex(ValueError, "Only 5 available"):
            self.sales.record_sale(4, 6)
        self.assertEqual(self.cursor.execute.call_count, 1)
        self.connection.commit.assert_not_called()
        self.connection.rollback.assert_called_once()

    def test_insert_failure_rolls_back(self):
        self.cursor.execute.side_effect = [None, None, RuntimeError("Insert failed")]
        with self.assertRaisesRegex(RuntimeError, "Insert failed"):
            self.sales.record_sale(4, 1)
        self.connection.rollback.assert_called_once()
        self.connection.commit.assert_not_called()
