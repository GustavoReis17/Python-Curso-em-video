from Funcionario import Funcionario

class Desenvolvedor(Funcionario):
    def __init__(self, nome, salario):
        super().__init__(nome, salario)

    # Implementação específica do bónus para Desenvolvedor (10%)
    def calcular_bonus(self):
        return self.salario * 0.10