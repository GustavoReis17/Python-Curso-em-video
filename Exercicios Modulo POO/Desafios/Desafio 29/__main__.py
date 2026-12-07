"""
Desafio 029: Diário Secreto (Encapsulamento)

Simule um diário secreto orientado a objectos.
O diário deve ter:
- Atributos privados '__segredos[]' e '__senha'.
- Métodos públicos para 'escrever(msg)' e 'ler(senha)'.
"""

from Diario import Diario
from rich import print, inspect
from rich.table import Table


def main():
    # Instanciamos o diário e definimos a senha como '0907'
    d1 = Diario('0907')

    # Escrevendo segredos usando o Setter (Sintaxe de atribuição)
    d1.escrever = "Magno é ruim no Arena"
    d1.escrever = "Gabreu só joga tiltado"
    d1.escrever = "Hoje vai ser uma festa"
    d1.escrever = "Bolo e guaraná"

    # Tentativa 1: Invasor tentando ler com senha errada
    print("\n--- Tentativa de Invasão ---")
    d1.ler('5907')

    # Tentativa 2: Dono lendo com a senha correcta
    print("\n--- Acesso Permitido ---")
    d1.ler('0907')


if __name__ == '__main__':
    main()