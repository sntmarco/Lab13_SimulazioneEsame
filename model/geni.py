from dataclasses import dataclass

@dataclass
class Geni:
    id: int
    cromosoma: int

    def __eq__(self, other):
        return isinstance(other, Geni) and self.id == other.id

    def __hash__(self):
        return hash(self.id)