import flet as ft
from UI.view import View
from database.DB_connect import DBConnect
from model.model import Model

class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model
        self._connessione_db = DBConnect.get_connection()
        if self._connessione_db is None:
            self._view.show_alert("❌ Errore di connessione al database")

    def handle_graph(self, e):
        """ Handler per gestire creazione del grafo """""
        self._model.build_grafo()
        vertici = self._model.numero_vertici()
        archi = self._model.numero_archi()

        self._view.lista_visualizzazione_1.controls.clear()
        self._view.lista_visualizzazione_1.controls.append(
            ft.Text(f"Numero di vertici: {vertici}, Numero di archi: {archi}")
        )
        min_p, max_p = self._model.get_edges_weight_min_max()
        self._view.lista_visualizzazione_1.controls.append(ft.Text(f"Peso min: {min_p:.2f}, Peso max: {max_p:.2f}"))
        self._view.page.update()

    def handle_conta_edges(self, e):
        """ Handler per gestire il conteggio degli archi """""
        soglia = self._view.txt_name.value
        if soglia != "":
            self._view.show_alert("Inserire un numero")
        soglia = float(soglia)
        if soglia < 3 or soglia > 7:
            self._view.show_alert("Inserire un numero compreso tra 3 e 7")
        minori, maggiori = self._model.conta_edges(soglia)
        self._view.lista_visualizzazione_2.controls.clear()
        self._view.lista_visualizzazione_2.controls.append(
            ft.Text(f"Numero di archi con peso maggiore della soglia: {maggiori}"))
        self._view.lista_visualizzazione_2.controls.append(
            ft.Text(f"Numero di archi con peso minore della soglia: {minori}"))

    def handle_ricerca(self, e):
        """ Handler per gestire il problema ricorsivo di ricerca del cammino """""
        # TODO