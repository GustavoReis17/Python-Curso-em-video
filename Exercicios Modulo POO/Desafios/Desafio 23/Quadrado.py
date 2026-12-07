# Não precisamos importar ABC aqui novamente, pois ao herdar de Poligono, 
# o Quadrado já entra na hierarquia. Mas não tem problema deixar!
from Poligono import Poligono

class Quadrado(Poligono):
    def __init__(self, lado):
        # super() chama o construtor da classe pai (Poligono).
        # Como todo quadrado tem 4 lados, já passamos esse valor fixo para o pai.
        super().__init__(qt_lados=4)
        self.lado = lado

    # Cumprindo o contrato: implementando os métodos obrigatórios
    def perimetro(self):
        return self.lado * 4

    def area(self):
        return self.lado ** 2