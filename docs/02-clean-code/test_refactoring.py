import unittest

import after
import before


class TestPricing(unittest.TestCase):
    def check_total(self, price, quantity, category, expected):
        for module in (before, after):
            with self.subTest(version=module.__name__):
                actual = module.f(a=price, b=quantity, c=category)
                self.assertAlmostEqual(actual, expected)

    def test_type_one(self):
        self.check_total(100, 2, 1, 180)

    def test_type_two(self):
        self.check_total(100, 2, 2, 160)

    def test_unknown_type(self):
        self.check_total(100, 2, 99, 200)

    def test_zero_quantity(self):
        self.check_total(100, 0, 1, 0)

    def test_negative_quantity(self):
        self.check_total(100, -1, 2, 0)

    def test_zero_price(self):
        self.check_total(0, 2, 2, 0)

    def test_negative_price(self):
        self.check_total(-100, 2, 1, 0)
