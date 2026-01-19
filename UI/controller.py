import flet as ft
from UI.view import View
from model.model import Model
from database.DB_connect import DBConnect

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model
        self.vertici = []
        self.soglia = None

        self._connessione_db = DBConnect.get_connection()
        if self._connessione_db is None:
            self._view.show_alert("❌ Errore di connessione al database")

    def handle_graph(self, e):
        """ Handler per gestire creazione del grafo """""
        if self._connessione_db is None:
            self._view.show_alert("❌ Errore di connessione al database")
            return
        self.vertici = self._model.get_vertici()
        vertici, archi = self._model.crea_grafo()
        self._view.lista_visualizzazione_1.controls.clear()
        self._view.lista_visualizzazione_2.controls.clear()
        self._view.lista_visualizzazione_3.controls.clear()
        self._view.txt_name.value = ""
        self._view.lista_visualizzazione_1.controls.append(
            ft.Text(f"Numero di vertici: {vertici}  Numero di archi: {archi}"))
        self._view.update()
        min, max = self._model.informazioni_archi()
        self._view.lista_visualizzazione_1.controls.append(
            ft.Text(f"Informazioni sui pesi degli archi: Valore minimo -->  {min}  |  Valore massimo -->  {max}"))
        self._view.txt_name.disabled = False
        self._view.update()

    def handle_conta_edges(self, e):
        """ Handler per gestire il conteggio degli archi """""
        if self._connessione_db is None:
            self._view.show_alert("❌ Errore di connessione al database")
            return
        if self._model.G.number_of_nodes() == 0:
            self._view.show_alert("Crea il grafo prima di avviare la ricerca")
            return

        self.soglia = self._view.txt_name.value
        if self.soglia is None:
            self._view.show_alert("Inserire un valore soglia")
            return
        try:
            self.soglia = float(self.soglia)
        except (ValueError, TypeError):
            self._view.show_alert("Inserire un valore soglia in un formato corretto")
            self._view.txt_name.value = ""
            return
        if self.soglia not in range(3,8):
            self._view.show_alert("Inserire un valore soglia compreso tra 3 e 7")
            self._view.txt_name.value = ""
            return
        minori, maggiori = self._model.conta_archi(self.soglia)
        self._view.lista_visualizzazione_2.controls.clear()
        self._view.lista_visualizzazione_2.controls.append(
            ft.Text(f"Numero di archi con peso maggiore della soglia: {maggiori}"))
        self._view.lista_visualizzazione_2.controls.append(
            ft.Text(f"Numero di archi con peso minore della soglia: {minori}"))
        self._view.update()

    def handle_ricerca(self, e):
        """ Handler per gestire il problema ricorsivo di ricerca del cammino """""
        if self._connessione_db is None:
            self._view.show_alert("❌ Errore di connessione al database")
            return
        if self._model.G.number_of_nodes() == 0:
            self._view.show_alert("Crea il grafo prima di avviare la ricerca")
            return

        best_solution, best_value = self._model.calcola_percorso_ottimo()
        self.stampa_percorso(best_solution, best_value)

    def stampa_percorso(self, best_solution, best_value):
        self._view.lista_visualizzazione_3.controls.clear()
        self._view.lista_visualizzazione_3.controls.append(
            ft.Text(f"Numero archi percorso più lungo: {len(best_solution) - 1}"))
        self._view.lista_visualizzazione_3.controls.append(
            ft.Text(f"Peso cammino massimo: {best_value}"))
        for i in range(len(self._model.best_solution) - 1):
            u = self._model.best_solution[i]
            v = self._model.best_solution[i + 1]

            peso = self._model.G[u][v]["weight"]
            self._view.lista_visualizzazione_3.controls.append(
                ft.Text(f"{u} -> {v} | peso={peso}"))
        self._view.update()