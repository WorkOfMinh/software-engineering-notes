import unittest

import state as m


class Basic(unittest.TestCase):
    def test_on(self):
        lamp = m.Lamp()
        lamp.press()
        self.assertIsInstance(lamp.state, m.On)

    def test_toggle(self):
        lamp = m.Lamp()
        lamp.press()
        lamp.press()
        self.assertIsInstance(lamp.state, m.Off)


class Advanced(unittest.TestCase):
    def test_close(self):
        t = m.Ticket()
        t.assign()
        t.close()
        self.assertIsInstance(t.phase, m.Closed)

    def test_reject(self):
        t = m.Ticket()
        with self.assertRaises(ValueError):
            t.close()
        self.assertIsInstance(t.phase, m.Open)

    def test_reopen(self):
        t = m.Ticket()
        t.assign()
        t.close()
        t.reopen()
        self.assertIsInstance(t.phase, m.Open)

    def test_cannot_assign_closed_ticket(self):
        ticket = m.Ticket()
        ticket.assign()
        ticket.close()

        with self.assertRaises(ValueError):
            ticket.assign()

        self.assertIsInstance(ticket.phase, m.Closed)

    def test_cannot_reopen_open_ticket(self):
        ticket = m.Ticket()

        with self.assertRaises(ValueError):
            ticket.reopen()

        self.assertIsInstance(ticket.phase, m.Open)
