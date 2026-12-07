from abc import ABC, abstractmethod

# Classe abstrata que serve de molde para qualquer meio de transporte
class Transporte(ABC):
    def __init__(self, dist):
        self.dist = dist
        self.frete = 0

    # Método abstrato: Obriga todas as filhas a terem sua própria regra de cálculo
    @abstractmethod
    def calc_frete(self):
        pass