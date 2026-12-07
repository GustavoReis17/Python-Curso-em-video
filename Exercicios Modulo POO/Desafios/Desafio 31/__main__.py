"""
Desafio 031: Retângulo (Encapsulamento Protegido e Tuplos)

Crie uma classe que represente um retângulo pelas suas medidas e área.
A classe deve conter:
- Atributos protegidos: '_base', '_altura', '_area'.
- Propriedades (get/set): '@base', '@altura', '@medidas', '@area'.
"""

from Retangulo import Retangulo
from rich import print, inspect


def main():
    # Instanciamos o rectângulo vazio
    t1 = Retangulo()

    # Ao passar (10, 12), estamos a passar um Tuplo.
    # O setter '@medidas.setter' é accionado, desempacota o (10, 12),
    # calcula a área (120) e desenha a tabela de imediato!
    t1.medidas = (10, 12)

    # Podes usar o inspect para ver o estado interno dos atributos protegidos
    # inspect(t1, private=True, methods=True)


if __name__ == '__main__':
    main()