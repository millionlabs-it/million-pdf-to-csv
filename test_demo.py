import csv
import tempfile
import unittest
from pathlib import Path
from make_demo import create_demo
from extract import extract

class DemoTest(unittest.TestCase):
    def test_extraction(self):
        with tempfile.TemporaryDirectory() as folder:
            pdf = Path(folder) / "sample.pdf"
            output = Path(folder) / "output.csv"
            create_demo(pdf)
            self.assertEqual(extract(pdf, output), 3)

            with output.open(encoding="utf-8-sig") as file:
                rows = list(csv.reader(file, delimiter=";"))

            self.assertEqual(rows[1], ["A101", "Monitor", "149,00"])
            self.assertEqual(rows[2], ["A102", "Keyboard", "25,00"])
            self.assertEqual(rows[3], ["A103", "Mouse", "15,00"])

if __name__ == "__main__":
    unittest.main()
