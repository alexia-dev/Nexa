from kivymd.app import MDApp

from core.money import format_brl
from repositories.search import SearchRepository
from screens.base import NexaScreen


class CentralScreen(NexaScreen):
    def search(self):
        query = self.ids.search_input.text.strip()
        if not query:
            self.ids.search_result.text = "Digite algo para pesquisar."
            return

        app = MDApp.get_running_app()
        rows = SearchRepository(app.database).search(query)
        matches = []
        for row in rows:
            detail = (
                row["detail"] if row["module"] == "Instrua"
                else format_brl(row["value_cents"])
            )
            matches.append(f"{row['module']} • {row['patient_name']} • {detail}")
        if len(rows) == 100:
            matches.append("Primeiros 100 resultados. Refine a pesquisa.")
        self.ids.search_result.text = (
            "\n".join(matches)
            if matches
            else "Nenhum resultado encontrado nos dados locais."
        )
