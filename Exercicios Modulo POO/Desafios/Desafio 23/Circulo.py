from Poligono import Poligono
import math

class Circulo(Poligono):
    def __init__(self, raio):
        # Circulos não têm lados retos, então passamos 0 para o pai.
        super().__init__(qt_lados=0)
        self.raio = raio

    # Cumprindo o contrato com fórmulas matemáticas reais
    def perimetro(self):
        # Fórmula da circunferência: 2 * π * raio
        return 2 * math.pi * self.raio

    def area(self):
        # Fórmula da área: π * raio²
        return math.pi * (self.raio ** 2)