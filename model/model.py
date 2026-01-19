import networkx as nx
from database.dao import DAO
from operator import itemgetter

class Model:
    def __init__(self):
        self.G = nx.DiGraph()
        self.vertici = []
        self.soglia = None
        self.lista_nodi = []

    def get_vertici(self):
        self.vertici = DAO.get_vertici()
        print(self.vertici)
        return self.vertici

    def crea_grafo(self):
        self.lista_nodi = []
        self.G.clear()
        for vertice1 in self.vertici:
            for vertice2 in self.vertici:
                if vertice1 != vertice2:
                    peso = DAO.get_peso(vertice1, vertice2)
                    if peso is None:
                        continue
                    try:
                        peso = float(peso)
                    except (ValueError, TypeError):
                        print("Errore formato peso tra archi del grafo")
                        return
                    self.G.add_edge(vertice1, vertice2, weight=peso)
                    print(vertice1, vertice2, peso)
                    self.lista_nodi.append((vertice1, vertice2, peso))
        print(self.G)
        return self.G.number_of_nodes(), self.G.number_of_edges()

    def informazioni_archi(self):
        peso_min = float("inf")
        peso_max = float("-inf")
        for u,v,data in self.G.edges(data=True):
            peso = data.get("weight", 0)
            if peso < peso_min:
                peso_min = peso
            if peso > peso_max:
                peso_max = peso
        return peso_min, peso_max

    def conta_archi(self, soglia):
        self.soglia = soglia
        minori = 0
        maggiori = 0
        for u,v,data in self.G.edges(data=True):
            peso = data.get("weight", 0) #self.G[u][v]["weight"]
            if peso < soglia:
                minori += 1
            if peso > soglia:
                maggiori += 1
        return minori, maggiori


    def calcola_percorso_ottimo(self):
        self.lista_nodi = sorted(self.lista_nodi, key = itemgetter(2), reverse = True)
        print(self.lista_nodi)

        self.best_solution = []
        self.best_value = float("-inf")  # float("inf") se percorso min - oppure float("-inf") se percorso max

        for nodo in self.G.nodes():
            self._ricorsione(
                parziale=[nodo],
                visitati={nodo},
                valore_corrente=0,
                ultimo_peso=-1
            )
        self.stampa_percorso()
        print(self.best_value)
        return self.best_solution, self.best_value

    def _ricorsione(self, parziale, visitati, valore_corrente, ultimo_peso):

        # aggiorna sempre il best (> percorso max, < percorso min) oppure (len(parziale) == L)  oppure  (parziale[-1] == nodo_finale)
        if valore_corrente > self.best_value:
            self.best_value = valore_corrente
            self.best_solution = parziale[:]

        nodo_corrente = parziale[-1]

        for vicino in self.G.neighbors(nodo_corrente):

            if vicino in visitati:
                continue

            peso = self.G[nodo_corrente][vicino]["weight"]

            # vincolo: pesi maggiori soglia
            if peso < self.soglia:
                continue

            parziale.append(vicino)
            visitati.add(vicino)

            self._ricorsione(
                parziale,
                visitati,
                valore_corrente + peso,
                peso
            )

            visitati.remove(vicino)
            parziale.pop()

    def stampa_percorso(self):
        peso_massimo = 0
        for i in range(len(self.best_solution) - 1):
            u = self.best_solution[i]
            v = self.best_solution[i + 1]

            peso = self.G[u][v]["weight"]
            peso_massimo += float(peso)
            print(f"{u} -> {v} | peso={peso}")