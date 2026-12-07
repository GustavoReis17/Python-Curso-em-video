"""
Desafio 034: Cálculo de Bónus Salarial (Herança, Polimorfismo e Dunder Methods)

Crie a seguinte estrutura de classes para calcular bônus salarial:
- Classe abstrata 'Funcionario' com 'nome', 'salario' e o método abstrato 'calcular_bonus()'.
- Classes filhas 'Gerente', 'Designer' e 'Desenvolvedor' com os seus próprios cálculos.
"""

from Gerente import Gerente
from Desenvolvedor import Desenvolvedor
from Designer import Designer
from rich import print


def main():
    # Instanciação dos funcionários com os seus respectivos salários iniciais
    g = Gerente('João', 20000)
    d = Designer('Cristian', 10000)
    de = Desenvolvedor('Gustavo', 15000)

    # A MAGIA ACONTECE AQUI:
    # O 'print' da biblioteca rich reconhece objetos que possuem o método '__rich__'.
    # Em vez de imprimir o endereço de memória do objeto (ex: <Gerente object at 0x...>),
    # ele chama o __rich__() internamente, calcula o bónus dinamicamente e exibe o texto formatado!
    print(g)
    print(d)
    print(de)


if __name__ == '__main__':
    main()