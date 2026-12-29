import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from core.money import parse_brl_to_cents, format_brl
from core.database import Database

class QualityTests(unittest.TestCase):
    def test_values(self):
        for value in ("1.234,56", "1234.56", "R$ 1234,56"):
            self.assertEqual(parse_brl_to_cents(value), 123456)
        self.assertEqual(parse_brl_to_cents("0"), 0)
        self.assertEqual(format_brl(123456), "R$ 1234,56")

    def test_invalid(self):
        for value in ("nan", "inf", "-1", "1,234", "1,2,3", ""):
            self.assertIsNone(parse_brl_to_cents(value))

    def test_persist_and_read(self):
        with TemporaryDirectory() as directory:
            db = Database(Path(directory) / "test.db")
            db.execute("INSERT INTO appointments(patient_name,appointment_type,created_at) VALUES (?,?,?)", ("Demo","Consulta","2026-12-29"))
            self.assertEqual(db.fetch_all("SELECT COUNT(*) AS n FROM appointments")[0]["n"], 1)
