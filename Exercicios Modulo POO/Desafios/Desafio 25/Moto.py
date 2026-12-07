from Transportes import Transporte

class Moto(Transporte):
    def __init__(self, dist):
        super().__init__(dist)
        # Fator de cálculo específico do Drone (R$ 9,50 por km)
        self.fator = 9.50

    def calc_frete(self):
        # Regra de negócio: Drone só faz entregas curtas (máximo 10km)
        if self.dist <= 10:
            self.frete = self.fator * self.dist
            return f'R$ {self.frete:.2f}'
        else:
            return 'Erro: Raio máximo 10km !!'