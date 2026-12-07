"""
Desafio 038: Agregação e Sobrecarga de Operadores

Implemente a estrutura com agregação, incluindo sobrecarga do operador +
para adicionar produtos ao carrinho de compras.
"""

from Produto import Produto
from Carrinho import Carrinho
from rich import print


def main():
    # Instanciamos os produtos de forma independente
    p1 = Produto('Mouse', 360.12)
    p2 = Produto('Teclado', 520.00)
    p3 = Produto('Placa de video', 2500.00)
    p4 = Produto('Placa mae', 2135.00)
    p5 = Produto('Memoria', 1325.00)

    # Criamos os carrinhos
    c1 = Carrinho()
    c2 = Carrinho()

    # A sobrecarga do operador (+) em acção:
    # Por baixo dos panos, o Python está a fazer c1.__add__(p1).__add__(p2)...
    c1 = c1 + p1 + p2 + p3

    # Detalhe técnico avançado: Como o __add__ altera o 'self' e retorna o 'self',
    # ao fazer "c2 = c1 + ...", c2 torna-se exatamente o mesmo objecto na memória que c1!
    c2 = c1 + p4 + p5

    # O print chama automaticamente o método __rich__() do carrinho
    print(c2)


if __name__ == '__main__':
    main()