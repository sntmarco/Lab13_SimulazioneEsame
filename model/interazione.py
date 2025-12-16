from dataclasses import dataclass

@dataclass
class Interazione:
    cromosoma1: int
    cromosoma2: int
    id_gene1: int
    id_gene2: int
    somma_correlazione: float

    def __eq__(self, other):
        return isinstance(other, Interazione) and Interazione.somma_correlazione==other.somma_correlazione