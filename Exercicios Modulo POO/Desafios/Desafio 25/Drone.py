from Transportes import Transporte


class Drone(Transporte):
    def __init__(self,dist):
        super().__init__(dist)
        self.fator = 9.5

    def calc_frete(self):
        if self.dist <= 10:
            self.frete = self.fator * self.dist
            return f'R$ {self.frete}'
        else:
            return 'Raio maximo 10km !!'