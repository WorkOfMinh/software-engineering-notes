"""01 Basic: one shared display. 03 Advanced: a thread-safe counter."""

from threading import Lock


class Display:
    """Single-thread example only."""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.message = ""
        return cls._instance


class TicketCounter:
    _instance = None
    _creation_lock = Lock()

    def __new__(cls):
        with cls._creation_lock:
            if cls._instance is None:
                obj = super().__new__(cls)
                obj._value = 0
                obj._value_lock = Lock()
                cls._instance = obj
            return cls._instance

    def next_id(self):
        with self._value_lock:
            self._value += 1
            return self._value
