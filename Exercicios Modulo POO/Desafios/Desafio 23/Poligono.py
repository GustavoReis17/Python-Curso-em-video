# 'ABC' significa Abstract Base Class (Classe Base Abstrata).
# 'abstractmethod' é um decorador para forçar que os filhos implementem um método.
from abc import ABC, abstractmethod

class Poligono(ABC):
    def __init__(self, qt_lados):
        self.qt_lados = qt_lados

    # O @abstractmethod transforma este método em uma OBRIGAÇÃO.
    # A classe Poligono em si não sabe calcular área ou perímetro (pois é abstrata),
    # mas ela obriga qualquer classe que herdar dela a ter esses métodos!
    @abstractmethod
    def perimetro(self):
        pass

    @abstractmethod
    def area(self):
        pass