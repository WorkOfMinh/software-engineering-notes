import unittest
from unittest.mock import Mock

import strategy as m


class Basic(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(m.Shipping(m.standard).quote(2), 10)

    def test_swap(self):
        s = m.Shipping(m.standard)
        s.rate = m.express
        self.assertEqual(s.quote(2), 20)

    def test_invalid_weight(self):
        for kg in (-1, 0):
            with self.subTest(kg=kg):
                rate = Mock()
                shipping = m.Shipping(rate)

                with self.assertRaises(ValueError):
                    shipping.quote(kg)

                rate.assert_not_called()


class Advanced(unittest.TestCase):
    def test_keyword(self):
        self.assertEqual(m.Router(m.by_keywords).route("WiFi"), "IT")

    def test_new_policy(self):
        self.assertEqual(m.Router(lambda _: "Billing").route("WiFi"), "Billing")

    def test_invalid(self):
        policy = Mock()
        with self.assertRaises(ValueError):
            m.Router(policy).route(" ")
        policy.assert_not_called()
