import pytest

from core.database import Database
from repositories.appointments import AppointmentRepository
from repositories.billing import BillingRepository
from repositories.search import SearchRepository


def test_search_covers_old_entries_and_modules(tmp_path):
    database = Database(tmp_path / "test.db")
    appointments = AppointmentRepository(database)
    billing = BillingRepository(database)
    appointments.create("Pessoa Fictícia A", "Revisão")
    billing.create("Pessoa Fictícia A", 1200)
    for i in range(30):
        appointments.create(f"Exemplo {i}", "Consulta")
    search = SearchRepository(database)
    rows = search.search("FICTICIA")
    assert {row["module"] for row in rows} == {"Instrua", "Nexa Bill"}
    assert len(rows) == 2
    assert len(search.search("revisao")) == 1
    assert search.search("nada aqui") == []
    assert search.search(" ") == []


def test_search_treats_input_as_literal_and_limits_results(tmp_path):
    database = Database(tmp_path / "test.db")
    appointments = AppointmentRepository(database)
    appointments.create("Exemplo % único", "Consulta")
    appointments.create("Outro exemplo", "Consulta")
    search = SearchRepository(database)
    assert len(search.search("%")) == 1
    assert search.search("' OR 1=1 --") == []
    assert len(search.search("exemplo", limit=1)) == 1
    with pytest.raises(ValueError):
        search.search("exemplo", limit=251)
