import networkx as nx
from database.dao import DAO

class Model:
    def __init__(self):
        self.G = nx.DiGraph()
        self._geni = None
        self._correlazione_geni = None

    def build_grafo(self):
        self.G.clear()
        self._geni = DAO.get_geni()
        self._correlazione_geni = DAO.get_correlazione_geni()
        for c in self._correlazione_geni:
            self.G.add_edge(c.cromosoma1, c.cromosoma2, weight=c.somma_correlazione)

    def numero_vertici(self):
        return self.G.number_of_nodes()

    def numero_archi(self):
        return self.G.number_of_edges()

    def get_edges_weight_min_max(self):
        peso_min = float('inf')
        peso_max = float('-inf')
        for u, v, data in self.G.edges(data=True):
            weight = data.get('weight', 1)
            if weight > peso_max:
                peso_max = weight
            if weight < peso_min:
                peso_min = weight
        return peso_min, peso_max

    def conta_edges(self, soglia):
        minori = 0
        maggiori = 0
        for u, v, data in self.G.edges(data=True):
            weight = data.get('weight')
            if weight < soglia:
                minori += 1
            elif weight > soglia:
                maggiori += 1
        return minori, maggiori