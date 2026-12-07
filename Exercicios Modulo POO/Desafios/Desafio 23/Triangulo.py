from abc import ABC, abstractmethod
from Poligono import Poligono

class Triangulo(Poligono):
    def __init__(self, lado1, lado2, lado3):
        self.lado1 = lado1