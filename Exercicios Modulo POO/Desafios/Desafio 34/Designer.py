from Funcionario import Funcionario

class Designer(Funcionario):
    def __init__(self, nome, salario):
        super().__init__(nome, salario)

    # Implementação específica do bónus para Designer (8%)
    def calcular_bonus(self):
        return self.salario * 0.08