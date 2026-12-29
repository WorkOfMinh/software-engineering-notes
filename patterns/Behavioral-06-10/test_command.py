import unittest

import command as m


class Basic(unittest.TestCase):
    def test_deferred(self):
        lamp = m.Lamp()
        m.SwitchOn(lamp)
        self.assertFalse(lamp.on)

    def test_execute(self):
        lamp = m.Lamp()
        m.press(m.SwitchOn(lamp))
        self.assertTrue(lamp.on)


class Advanced(unittest.TestCase):
    def test_lifo(self):
        t, h = m.Ticket("A"), m.History()
        h.run(m.Assign(t, "B"))
        h.run(m.Assign(t, "C"))
        self.assertEqual(t.owner, "C")
        h.undo()
        self.assertEqual(t.owner, "B")
        h.undo()
        self.assertEqual(t.owner, "A")

    def test_empty(self):
        with self.assertRaises(ValueError):
            m.History().undo()

    def test_invalid(self):
        t, h = m.Ticket("A"), m.History()
        with self.assertRaises(ValueError):
            h.run(m.Assign(t, " "))
        self.assertEqual(h.stack, [])

    def test_undo_before_execute(self):
        ticket = m.Ticket("A")
        command = m.Assign(ticket, "B")

        with self.assertRaises(ValueError):
            command.undo()

        self.assertEqual(ticket.owner, "A")
