from Funcionario import Funcionario

class Gerente(Funcionario):
    def __init__(self, nome, salario):
        super().__init__(nome, salario)

    # Implementação específica do bónus para Gerente (15%)
    def calcular_bonus(self):
        return self.salario * 0.15