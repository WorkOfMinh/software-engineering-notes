from collections.abc import Callable
from dataclasses import dataclass


def standard(kg):
    return 5 * kg


def express(kg):
    return 10 * kg


@dataclass
class Shipping:
    rate: Callable[[int], int]

    def quote(self, kg):
        if kg <= 0:
            raise ValueError("positive weight required")
        return self.rate(kg)


# Advanced
def by_keywords(text):
    return "IT" if "wifi" in text.casefold() else "Manual"


@dataclass
class Router:
    policy: Callable[[str], str]

    def route(self, text):
        if not text.strip():
            raise ValueError("empty ticket")
        return self.policy(text.strip())
