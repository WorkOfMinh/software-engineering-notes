import csv
import io
import json
import unittest

from factory_method import CsvJob, ExportJob, JsonJob, RoadLogistics, SeaLogistics


class Basic(unittest.TestCase):
    def test_road(self):
        self.assertEqual(RoadLogistics().dispatch("A"), "A: road")

    def test_sea(self):
        self.assertEqual(SeaLogistics().dispatch("A"), "A: sea")


class Advanced(unittest.TestCase):
    def test_json(self):
        self.assertEqual(json.loads(JsonJob().export(" 01 ", " Lỗi ")),
                         {"id": "01", "title": "Lỗi"})

    def test_csv(self):
        title = 'Lỗi, "A"\nB'
        data = CsvJob().export("01", title)
        rows = list(csv.DictReader(io.StringIO(data)))
        self.assertEqual(rows, [{"id": "01", "title": title}])

    def test_validation(self):
        for job in (CsvJob(), JsonJob()):
            for values in ((" ", "OK"), ("01", " ")):
                with (
                    self.subTest(job=job, values=values),
                    self.assertRaises(ValueError),
                ):
                    job.export(*values)

    def test_extension(self):
        class TextWriter:
            def write(self, row):
                return row["title"]

        class TextJob(ExportJob):
            def create_writer(self):
                return TextWriter()

        self.assertEqual(TextJob().export("1", " Demo "), "Demo")
