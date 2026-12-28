import unittest

from password_validator import is_valid


class TestPassword(unittest.TestCase):

    def test_eight_characters(self):
        password = "Abcdef12" ## Arrange

        result = is_valid(password)  ## Act

        self.assertIs(result, True) ## Assert
    def test_seven_characters(self):
        password = "Abcde12"

        result = is_valid(password)

        self.assertIs(result, False)

    def test_nine_characters(self):
        password = "Abcdefg12"

        result = is_valid(password)

        self.assertIs(result, True)

    def test_empty_password(self):
        password = ""

        result = is_valid(password)

        self.assertIs(result, False)

    def test_missing_uppercase(self):
        password = "abcdefg1"

        result = is_valid(password)

        self.assertIs(result, False)

    def test_missing_lowercase(self):
        password = "ABCDEFG1"

        result = is_valid(password)

        self.assertIs(result, False)

    def test_missing_digit(self):
        password = "Abcdefgh"

        result = is_valid(password)

        self.assertIs(result, False)

    def test_password_with_space(self):
        password = "Abcd 123"

        result = is_valid(password)

        self.assertIs(result, False)

    def test_password_with_tab(self):
        password = "Abcd\t123"

        result = is_valid(password)

        self.assertIs(result, False)
