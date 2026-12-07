from abc import ABC, abstractmethod

# Classe abstrata que serve de base para qualquer tipo de funcionário
class Funcionario(ABC):
    def __init__(self, nome):
        self.nome = nome
        self.sal_bruto = 0
        # Valores padrão definidos pelo diagrama de classes
        self.sal_min = 1612
        self.inss = 7.5 / 100
        self.salario = 0

    # Método abstrato: Obriga as filhas a ensinarem como chegar no Salário Bruto[cite: 24]
    @abstractmethod
    def calcula_salario(self):
        pass

    # Método concreto: Como a regra do INSS é igual para todos, a classe pai
    # já resolve isso sozinha, evitando que você repita código nas filhas.
    def analisar_salario(self):
        desconto = self.sal_bruto * self.inss
        self.salario = self.sal_bruto - desconto

        # Calcula a equivalência em salários mínimos
        self.qtd_sal_minimo = self.salario / self.sal_min