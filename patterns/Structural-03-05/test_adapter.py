import unittest
from unittest.mock import Mock

from adapter import (
    FormAdapter,
    LegacySensor,
    MailAdapter,
    SensorAdapter,
    Source,
    Ticket,
)


class Basic(unittest.TestCase):
    def test_freezing(self):
        self.assertEqual(SensorAdapter(LegacySensor(32)).celsius(), 0)

    def test_body_temperature(self):
        self.assertAlmostEqual(SensorAdapter(LegacySensor(98.6)).celsius(), 37)


class Advanced(unittest.TestCase):
    def test_sources_agree(self):
        inbox, form = Mock(), Mock()

        inbox.latest.return_value = {
            "message_id": " 01",
            "subject": " Lỗi ",
        }

        form.fetch_pair.return_value = ("01", "Lỗi")

        sources: list[Source] = [
            MailAdapter(inbox),
            FormAdapter(form),
        ]

        for source in sources:
            self.assertEqual(source.read(), Ticket("01", "Lỗi"))

    def test_missing_subject(self):
        inbox = Mock()
        inbox.latest.return_value = {"message_id": "3"}
        with self.assertRaises(ValueError):
            MailAdapter(inbox).read()

    def test_blank_id(self):
        form = Mock()
        form.fetch_pair.return_value = (" ", "Hello")
        with self.assertRaises(ValueError):
            FormAdapter(form).read()
