from kivymd.app import MDApp
from screens.base import NexaScreen


class AdminScreen(NexaScreen):
    def on_pre_enter(self, *args):
        self.refresh_status()

    def refresh_status(self):
        app = MDApp.get_running_app()
        appointments = app.database.fetch_all("SELECT COUNT(*) AS n FROM appointments")[0]["n"]
        billings = app.database.fetch_all("SELECT COUNT(*) AS n FROM billings")[0]["n"]
        self.ids.record_counts.text = f"Agendamentos locais: {appointments}\nLançamentos locais: {billings}"

