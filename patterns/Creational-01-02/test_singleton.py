import unittest
from concurrent.futures import ThreadPoolExecutor

from singleton import Display, TicketCounter


class Basic(unittest.TestCase):
    def test_identity(self):
        self.assertIs(Display(), Display())

    def test_shared_message(self):
        screen = Display()
        self.addCleanup(setattr, screen, "message", screen.message)
        screen.message = "A07"
        self.assertEqual(Display().message, "A07")


class Advanced(unittest.TestCase):
    def test_concurrent(self):
        def issue(_):
            counter = TicketCounter()
            return counter, counter.next_id()

        with ThreadPoolExecutor(max_workers=8) as pool:
            results = list(pool.map(issue, range(1000)))
        self.assertTrue(all(obj is results[0][0] for obj, _ in results))
        ids = sorted(number for _, number in results)
        self.assertEqual(ids, list(range(ids[0], ids[0] + 1000)))

    def test_no_reset(self):
        first = TicketCounter().next_id()
        self.assertEqual(TicketCounter().next_id(), first + 1)
