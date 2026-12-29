import unittest
from unittest.mock import Mock

import chain as m


class Basic(unittest.TestCase):
    def test_limit(self):
        self.assertEqual(m.refunds().handle(50), "Clerk")

    def test_forward(self):
        self.assertEqual(m.refunds().handle(51), "Manager")


class Advanced(unittest.TestCase):
    def test_priority(self):
        self.assertEqual(m.ticket_chain().handle("URGENT wifi"), "Duty")

    def test_fallback(self):
        self.assertEqual(m.ticket_chain().handle(" "), "Invalid")
        self.assertEqual(m.ticket_chain().handle("hello"), "Manual")
        self.assertEqual(m.ticket_chain().handle("WiFi"), "IT")

    def test_stop(self):
        tail = Mock()
        handler = m.Handler(lambda _: True, "Done", tail)
        self.assertEqual(handler.handle("A"), "Done")
        tail.handle.assert_not_called()
