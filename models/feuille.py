from models.composant import ComposantVentes
from abc import ABC, abstractmethod

class Feuille(ComposantVentes, ABC):
    def __init__(self, nom: str):
        super().__init__(nom)
        self._nom = nom
        self._ventes = []

    def ventes_totales(self) -> float:
        total = 0.0
        for v in self._ventes:
            if v["employe"] == self._nom:
                total += v["montant"]
        return total

    def nombre_transactions(self) -> int:
        count = 0
        for v in self._ventes:
            if v["employe"] == self._nom:
                count += 1
        return count