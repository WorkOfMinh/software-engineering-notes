from dataclasses import dataclass
from typing import Protocol


class Thermometer(Protocol):
    def celsius(self) -> float: ...


class LegacySensor:
    def __init__(self, value):
        self.value = value

    def fahrenheit(self):
        return self.value


class SensorAdapter:
    def __init__(self, sensor: LegacySensor):
        self.sensor = sensor

    def celsius(self):
        return (self.sensor.fahrenheit() - 32) * 5 / 9


# Advanced: normalize incompatible ticket sources
@dataclass(frozen=True)
class Ticket:
    key: str
    title: str


class Source(Protocol):
    def read(self) -> Ticket: ...


def normalize(key, title):
    if not all(isinstance(v, str) and v.strip() for v in (key, title)):
        raise ValueError("Expected non-empty ID and title")
    return Ticket(key.strip(), title.strip())


class MailAdapter:
    def __init__(self, inbox):
        self.inbox = inbox

    def read(self):
        mail = self.inbox.latest()
        return normalize(mail.get("message_id"), mail.get("subject"))


class FormAdapter:
    def __init__(self, form):
        self.form = form

    def read(self):
        key, title = self.form.fetch_pair()
        return normalize(key, title)
