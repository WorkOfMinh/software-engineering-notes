import unittest
from unittest.mock import Mock, patch

import solid_after as new
import solid_before as old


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
                self.assertEqual(
                    new.may_borrow(count, new.limit(maximum)),
                    old.may_borrow(role, count),
                )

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
        messages: list[str] = []
        new.Reminder(messages.append).send("Dune")
        self.assertEqual(messages, ["Return Dune"])

    def test_deliver_once(self):
        deliver = Mock()
        new.Reminder(deliver).send("Dune")
        deliver.assert_called_once_with("Return Dune")


class TestWithdrawal(unittest.TestCase):
    def test_withdraw_full_balance(self):
        account = new.CurrentAccount(100)

        account.withdraw(100)

        self.assertEqual(account.balance, 0)

    def test_invalid_withdrawal_preserves_balance(self):
        for amount in (-1, 0, 101):
            with self.subTest(amount=amount):
                account = new.CurrentAccount(100)

                with self.assertRaises(ValueError):
                    account.withdraw(amount)

                self.assertEqual(account.balance, 100)


class TestLegacyBehavior(unittest.TestCase):
    def test_unknown_role(self):
        with self.assertRaises(ValueError):
            old.may_borrow("guest", 0)

    def test_account_withdrawal(self):
        account = old.Account(100)

        account.withdraw(40)

        self.assertEqual(account.balance, 60)

        with self.assertRaises(ValueError):
            account.withdraw(61)

        self.assertEqual(account.balance, 60)

    def test_basic_printer(self):
        printer = old.BasicPrinter()

        self.assertEqual(printer.print_page("A"), "A")

        with self.assertRaises(NotImplementedError):
            printer.scan()

    def test_reminder_output(self):
        with patch("builtins.print") as output:
            old.Reminder().send("Dune")

        output.assert_called_once_with("Return Dune")
