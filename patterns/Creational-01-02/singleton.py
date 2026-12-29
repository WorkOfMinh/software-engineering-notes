"""01 Basic: one shared display. 03 Advanced: a thread-safe counter."""

from __future__ import annotations

from _thread import LockType
from threading import Lock
from typing import ClassVar


class Display:
    """Single-thread example only."""

    _instance: ClassVar[Display | None] = None

    message: str

    def __new__(cls) -> Display:
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.message = ""

        return cls._instance


class TicketCounter:
    _instance: ClassVar[TicketCounter | None] = None
    _creation_lock: ClassVar[LockType] = Lock()

    _value: int
    _value_lock: LockType

    def __new__(cls) -> TicketCounter:
        with cls._creation_lock:
            if cls._instance is None:
                obj = super().__new__(cls)
                obj._value = 0
                obj._value_lock = Lock()
                cls._instance = obj

            return cls._instance

    def next_id(self) -> int:
        with self._value_lock:
            self._value += 1
            return self._value
