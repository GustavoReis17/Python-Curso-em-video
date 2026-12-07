"""
Desafio 028: Termostato (Encapsulamento e Properties)

Implemente um termostato orientado a objectos.
O termostato deve ter:
- Um limite mínimo de 16ºC e máximo de 30ºC.
- Incrementos de 0.5ºC[cite: 34].
- Atributo privado '__temperatura' e propriedades '@temperatura' e '@ftemperatura'.
"""

from Temperatura import Termostato
from rich import print, inspect


def main():
    # Instanciamos o termostato (inicia com o valor padrão definido no construtor)
    t1 = Termostato()

    # A MAGIA DO ENCAPSULAMENTO EM PYTHON:
    # Isto parece uma atribuição de variável normal, mas por baixo dos panos, 
    # o Python está a chamar o método '@temperatura.setter' e a passar o '20' 
    # pelo filtro de segurança!
    t1.temperatura = 20

    # Tentativas inválidas (podes descomentar para testar o filtro do setter):
    # t1.temperatura = 10    -> Vai travar em 16
    # t1.temperatura = 40    -> Vai travar em 30
    # t1.temperatura = 20.3  -> Vai dar print de erro

    # Imprime a temperatura utilizando a propriedade de formatação '@ftemperatura'
    print(f'A temperatura actual é {t1.ftemperatura}')


if __name__ == '__main__':
    main()