"""Counterexamples for discussion. Some methods deliberately fail."""


# S: changing the display language affects the same class as grading.
class Grade:
    def passed(self, score):
        return score >= 5

    def label(self, score):
        return "Đạt" if self.passed(score) else "Chưa đạt"


# O: every new membership type changes this function.
def may_borrow(role, current):
    if role == "student":
        return current < 3
    if role == "teacher":
        return current < 5
    raise ValueError(role)


# L: callers expect every account to allow a withdrawal within its balance.
class Account:
    def __init__(self, balance):
        self.balance = balance

    def withdraw(self, amount):
        if not 0 < amount <= self.balance:
            raise ValueError(amount)
        self.balance -= amount


class LockedAccount(Account):
    def withdraw(self, amount):
        raise NotImplementedError


# I: a basic printer has to expose scan even though it cannot scan.
class BasicPrinter:
    def print_page(self, text):
        return text

    def scan(self):
        raise NotImplementedError


# D: the reminder chooses a specific output mechanism.
class Reminder:
    def send(self, book):
        print(f"Return {book}")
