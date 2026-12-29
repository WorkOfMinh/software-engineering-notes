import unittest
from unittest.mock import Mock

import observer as m


class Basic(unittest.TestCase):
    def test_broadcast(self):
        b = m.Bulletin()
        a, c = Mock(), Mock()
        b.subscribe(a)
        b.subscribe(c)
        b.publish("A")
        a.assert_called_once_with("A")
        c.assert_called_once_with("A")

    def test_unsubscribe(self):
        b, a = m.Bulletin(), Mock()
        b.subscribe(a)
        b.unsubscribe(a)
        b.publish("A")
        a.assert_not_called()


class Advanced(unittest.TestCase):
    def test_deduplicate(self):
        b, a = m.TicketFeed(), Mock()
        b.subscribe(a)
        b.subscribe(a)
        self.assertEqual(b.publish("T1"), [])
        a.assert_called_once_with("T1")

    def test_failure(self):
        b, a = m.TicketFeed(), Mock()
        error = TimeoutError()
        first = Mock(side_effect=error)
        b.subscribe(first)
        b.subscribe(a)
        self.assertEqual(b.publish("T1"), [(first, error)])
        a.assert_called_once_with("T1")

    def test_snapshot(self):
        b, a = m.TicketFeed(), Mock()
        b.subscribe(lambda _: b.unsubscribe(a))
        b.subscribe(a)
        b.publish("T1")
        a.assert_called_once_with("T1")
