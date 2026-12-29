"""01 Basic: delivery. 03 Advanced: export a ticket in multiple formats."""

import csv
import io
import json
from abc import ABC, abstractmethod
from typing import Protocol


class Vehicle(Protocol):
    def deliver(self) -> str: ...


class Truck:
    def deliver(self):
        return "road"


class Ship:
    def deliver(self):
        return "sea"


class Logistics(ABC):
    @abstractmethod
    def create_vehicle(self) -> Vehicle: ...

    def dispatch(self, order: str) -> str:
        return f"{order}: {self.create_vehicle().deliver()}"


class RoadLogistics(Logistics):
    def create_vehicle(self):
        return Truck()


class SeaLogistics(Logistics):
    def create_vehicle(self):
        return Ship()


class Writer(Protocol):
    def write(self, row: dict) -> str: ...


class JsonWriter:
    def write(self, row):
        return json.dumps(row, ensure_ascii=False)


class CsvWriter:
    def write(self, row):
        stream = io.StringIO(newline="")
        writer = csv.DictWriter(stream, fieldnames=["id", "title"])
        writer.writeheader()
        writer.writerow(row)
        return stream.getvalue()


class ExportJob(ABC):
    @abstractmethod
    def create_writer(self) -> Writer: ...

    def export(self, ticket_id: str, title: str) -> str:
        if not ticket_id.strip() or not title.strip():
            raise ValueError("id and title are required")
        row = {"id": ticket_id.strip(), "title": title.strip()}
        return self.create_writer().write(row)


class JsonJob(ExportJob):
    def create_writer(self):
        return JsonWriter()


class CsvJob(ExportJob):
    def create_writer(self):
        return CsvWriter()
