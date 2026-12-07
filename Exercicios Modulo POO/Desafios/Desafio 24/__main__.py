"""
Desafio 024: Cafeteira Orientada a Objetos (Design Pattern: Template Method)

Simule uma cafeteira orientada a objetos[cite: 11].
Implemente o seguinte diagrama de classes[cite: 11]:
- Classe abstrata 'BebidaQuente' com os métodos concretos 'preparar()', 'ferver_agua()'
  e os métodos abstratos 'misturar()' e 'servir()'[cite: 11].
- Classes filhas 'Cafe', 'Cha' e 'Leite' que herdam de 'BebidaQuente' e implementam
  seus próprios métodos 'misturar()' e 'servir()'[cite: 11].
"""

# O '*' importa todas as classes de dentro do arquivo
from Cafe import *
from Cha import *
from Leite import *


def main():
    # Instanciamos o Café.
    # Ao chamar .preparar(), o código vai lá na classe pai (BebidaQuente),
    # mas quando chega na hora de misturar e servir, ele puxa as regras específicas do Café!
    bebida = Cafe()
    bebida.preparar()

    # Fazemos o mesmo para o Chá
    bebida2 = Cha()
    bebida2.preparar()

    # E para o Leite
    bebida3 = Leite()
    bebida3.preparar()


if __name__ == '__main__':
    main()