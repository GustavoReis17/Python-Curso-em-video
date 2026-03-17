"""
Exercício 100: Faça um programa que tenha uma lista chamada números
e duas funções chamadas sorteia() e somaPar().
A primeira vai sortear 5 números e vai colocá-los dentro da lista
e a segunda vai mostrar a soma entre todos os valores PARES
sorteados pela função anterior.
"""

from random import randint
import time

# 1. Defino a função esperando receber uma LISTA (caixa)
def sorteia(lista):
    print('Sorteando 5 valores da lista: ', end='')
    for cont in range(0, 5):
        n = randint(1, 10)
        # O PULO DO GATO:
        # Eu dou append na lista que recebi.
        # Isso altera a lista original lá fora!
        lista.append(n)
        print(f'{n} ', end='', flush=True)
        time.sleep(0.3)
    print('PRONTO!')

# 2. Defino a soma esperando receber a LISTA inteira
def somaPar(lista):
    soma = 0
    # Varro a lista direto
    for valor in lista:
        if valor % 2 == 0:
            soma += valor
    print(f'Somando os valores pares de {lista}, temos {soma}')

# --- Programa Principal ---
Numsort = [] # Criei a lista vazia

# Chamo a função passando a MINHA lista vazia.
# A função vai encher ela pra mim.
sorteia(Numsort)

print('-' * 50)

# Chamo a soma passando a lista (que agora tá cheia!)
somaPar(Numsort)