"""Independent examples for each principle. Python 3.12."""

from collections.abc import Callable
from dataclasses import dataclass
from typing import Protocol


# S
def passed(score: float) -> bool:
    return score >= 5


def label(result: bool) -> str:
    return "Đạt" if result else "Chưa đạt"


# O
def may_borrow(current: int, policy: Callable[[int], bool]) -> bool:
    return policy(current)


def limit(max_books: int) -> Callable[[int], bool]:
    return lambda current: current < max_books


# L
class ReadableBalance(Protocol):
    @property
    def balance(self) -> int: ...


@dataclass(frozen=True)
class LockedAccount:
    balance: int


@dataclass
class CurrentAccount:
    balance: int

    def withdraw(self, amount: int) -> None:
        if not 0 < amount <= self.balance:
            raise ValueError(amount)
        self.balance -= amount


def get_balance(account: ReadableBalance) -> int:
    return account.balance


# I
class Printer(Protocol):
    def print_page(self, text: str) -> str: ...


class Scanner(Protocol):
    def scan(self) -> str: ...


def print_receipt(device: Printer, text: str) -> str:
    return device.print_page(text)


# D
class Reminder:
    def __init__(self, deliver: Callable[[str], None]):
        self.deliver = deliver

    def send(self, book: str) -> None:
        self.deliver(f"Return {book}")
