from Transportes import Transporte

class Caminhao(Transporte):
    def __init__(self, dist):
        super().__init__(dist)
        # Fator de cálculo específico do Caminhão (R$ 1,20 por km)
        self.fator = 1.20

    def calc_frete(self):
        # Regra de negócio: Caminhão só faz entregas longas (mínimo 50km)
        if self.dist >= 50:
            self.frete = self.fator * self.dist
            return f'R$ {self.frete:.2f}'
        else:
            return 'Erro: Raio mínimo 50km !!'