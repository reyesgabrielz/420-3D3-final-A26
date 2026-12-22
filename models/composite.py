from models.composant import ComposantVentes
from abc import ABC, abstractmethod

class Composite(ComposantVentes, ABC):
    def __init__(self, nom: str):
        super().__init__(nom)
        self._enfants: list[ComposantVentes] = []

    def ventes_totales(self) -> float:
        return sum(enfant.ventes_totales() for enfant in self._enfants)

    def nombre_transactions(self) -> int:
        return sum(enfant.nombre_transactions() for enfant in self._enfants)

    def ajouter(self, enfant: ComposantVentes) -> None:
        self._enfants.append(enfant)