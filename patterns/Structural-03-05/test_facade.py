import unittest
from unittest.mock import Mock, call

from facade import HelpDesk, HomeCinema


class Basic(unittest.TestCase):
    def test_order(self):
        app = Mock()
        HomeCinema(app.light, app.screen).watch("A")
        self.assertEqual(app.mock_calls, [call.light.dim(), call.screen.play("A")])


class Advanced(unittest.TestCase):
    def setUp(self):
        app = self.app = Mock()
        app.classifier.route.return_value = "IT"
        app.store.save.return_value = "T1"
        self.desk = HelpDesk(app.classifier, app.store, app.notifier)

    def test_success(self):
        self.assertEqual(self.desk.submit(" Wifi "), ("T1", "notified"))
        self.assertEqual(
            self.app.mock_calls,
            [
                call.classifier.route("Wifi"),
                call.store.save("Wifi", "IT"),
                call.notifier.send("T1", "IT"),
            ],
        )

    def test_empty(self):
        with self.assertRaises(ValueError):
            self.desk.submit(" ")
        self.assertEqual(self.app.mock_calls, [])

    def test_save_failure(self):
        self.app.store.save.side_effect = OSError()
        with self.assertRaises(OSError):
            self.desk.submit("Wifi")
        self.app.notifier.send.assert_not_called()

    def test_timeout(self):
        self.app.notifier.send.side_effect = TimeoutError()
        self.assertEqual(self.desk.submit("Wifi"), ("T1", "saved_notification_unknown"))
        self.app.store.save.assert_called_once_with("Wifi", "IT")
