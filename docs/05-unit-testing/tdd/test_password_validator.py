import unittest

from password_validator import is_valid


class TestPassword(unittest.TestCase):

    # Boundary Value Analysis

    def test_empty_password(self):
        self.assertIs(is_valid(""), False)

    def test_seven_characters(self):
        self.assertIs(is_valid("Abcde12"), False)

    def test_eight_characters(self):
        self.assertIs(is_valid("Abcdef12"), True)

    def test_nine_characters(self):
        self.assertIs(is_valid("Abcdefg12"), True)

    # Character requirements

    def test_missing_uppercase(self):
        self.assertIs(is_valid("abcdefg1"), False)

    def test_missing_lowercase(self):
        self.assertIs(is_valid("ABCDEFG1"), False)

    def test_missing_digit(self):
        self.assertIs(is_valid("Abcdefgh"), False)

    # Whitespace validation

    def test_password_with_space(self):
        self.assertIs(is_valid("Abcd 123"), False)

    def test_password_with_tab(self):
        self.assertIs(is_valid("Abcd\t123"), False)

    # Valid input

    def test_valid_long_password(self):
        self.assertIs(is_valid("HelloWorld123"), True)

    def test_accepts_uppercase_in_middle(self):
        self.assertIs(is_valid("abcDefg12"), True)

    def test_accepts_digit_in_middle(self):
        self.assertIs(is_valid("A1bcdefgh"), True)
