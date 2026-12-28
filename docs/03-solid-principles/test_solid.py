import unittest
from unittest.mock import Mock

import solid_before as old
import solid_after as new


class TestSRP(unittest.TestCase):
    def test_boundary(self):
        self.assertFalse(new.passed(4.9))
        self.assertTrue(new.passed(5))

    def test_label_preserves_output(self):
        for score in (4, 5):
            self.assertEqual(new.label(new.passed(score)), old.Grade().label(score))


class TestOCP(unittest.TestCase):
    def test_existing_limits(self):
        for role, maximum in (("student", 3), ("teacher", 5)):
            for count in (maximum - 1, maximum):
                self.assertEqual(new.may_borrow(count, new.limit(maximum)),
                                 old.may_borrow(role, count))

    def test_freeze_without_changing_caller(self):
        self.assertFalse(new.may_borrow(0, lambda count: False))


class TestLSP(unittest.TestCase):
    def test_old_contract_breaks(self):
        with self.assertRaises(NotImplementedError):
            old.LockedAccount(10).withdraw(1)

    def test_shared_read_contract(self):
        for account in (new.CurrentAccount(10), new.LockedAccount(10)):
            self.assertEqual(new.get_balance(account), 10)
            self.assertEqual(account.balance, 10)


class TestISP(unittest.TestCase):
    def test_print_only(self):
        class SimplePrinter:
            def print_page(self, text):
                return text

        self.assertEqual(new.print_receipt(SimplePrinter(), "A"), "A")

    def test_multifunction(self):
        class Copier:
            def print_page(self, text):
                return text.upper()

            def scan(self):
                return "copy"

        self.assertEqual(new.print_receipt(Copier(), "a"), "A")


class TestDIP(unittest.TestCase):
    def test_in_memory_delivery(self):
        messages = []
        new.Reminder(messages.append).send("Dune")
        self.assertEqual(messages, ["Return Dune"])

    def test_deliver_once(self):
        deliver = Mock()
        new.Reminder(deliver).send("Dune")
        deliver.assert_called_once_with("Return Dune")
