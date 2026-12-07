from abc import ABC, abstractmethod

# Classe abstrata Funcionario que serve de base para os diferentes cargos.
class Funcionario(ABC):
    def __init__(self, nome=None, salario=0):
        self.nome = nome
        # O salário é protegido (_) para não ser alterado sem passar pelo filtro do setter
        self._salario = salario

    # ==========================================
    # ENCAPSULAMENTO E VALIDAÇÃO
    # ==========================================
    @property
    def salario(self):
        return self._salario

    @salario.setter
    def salario(self, valor_sal):
        try:
            valor_convertido = float(valor_sal)

            # Regras de Negócio para o Salário:
            if valor_convertido < 0:
                print("Erro: O salário não pode ser um valor negativo!")
            elif valor_convertido < self._salario:
                print("Erro: Você não pode diminuir o salario! (Direito Adquirido)")
            else:
                self._salario = valor_convertido

        except ValueError:
            print("Erro: Por favor, informe um valor numérico válido!")

    # ==========================================
    # CONTRATO POLIMÓRFICO
    # ==========================================
    # Método abstrato que obriga as subclasses a implementarem o cálculo de bónus salarial.
    @abstractmethod
    def calcular_bonus(self):
        pass

    # ==========================================
    # INTEGRAÇÃO AVANÇADA COM A BIBLIOTECA RICH
    # ==========================================
    # O método mágico (dunder method) __rich__ ensina a biblioteca 'rich' a
    # como desenhar/imprimir este objeto quando fizermos `print(objeto)`.
    def __rich__(self):
        bonus = self.calcular_bonus()
        # self.__class__.__name__ pega automaticamente o nome da classe filha (Gerente, Designer, etc.)
        return f'O Funcionário [bold red]{self.__class__.__name__}[/] tem um Salário: R$[bold green]{self.salario:.2f}[/] e tem um bónus: R$[bold blue]{bonus:.2f}[/]'.replace('.', ',')