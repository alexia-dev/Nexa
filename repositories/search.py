"""Local, dependency-free search across Nexa modules using SQLite."""

from contextlib import closing
import unicodedata

from core.database import Database


def normalize(value: str) -> str:
    return "".join(
        char for char in unicodedata.normalize("NFKD", value.casefold())
        if not unicodedata.combining(char)
    )


class SearchRepository:
    def __init__(self, database: Database):
        self.database = database

    def search(self, query: str, limit: int = 100) -> list[dict]:
        needle = normalize(query.strip())
        if not needle:
            return []
        if not 1 <= limit <= 250:
            raise ValueError("Search limit must be between 1 and 250")
        with closing(self.database.connect()) as connection:
            connection.create_function("normalize", 1, normalize)
            rows = connection.execute(
                """
                SELECT 'Instrua' AS module, id, patient_name,
                       appointment_type AS detail, NULL AS value_cents, created_at
                FROM appointments
                WHERE instr(normalize(patient_name), ?) > 0
                   OR instr(normalize(appointment_type), ?) > 0
                UNION ALL
                SELECT 'Nexa Bill', id, patient_name, NULL, value_cents, created_at
                FROM billings
                WHERE instr(normalize(patient_name), ?) > 0
                ORDER BY created_at DESC, id DESC, module
                LIMIT ?
                """,
                (needle, needle, needle, limit),
            ).fetchall()
        return [dict(row) for row in rows]
