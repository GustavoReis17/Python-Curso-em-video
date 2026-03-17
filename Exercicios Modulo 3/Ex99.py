"""
Exercício 099: Faça um programa que tenha uma função chamada maior(),
que receba vários parâmetros com valores inteiros.
Seu programa tem que analisar todos os valores e dizer qual deles é o maior.
"""

import time


# 1. Definição da Função com * (Desempacotamento)
#    O '*num' significa: "Aceito quantos números vierem,
#    e vou guardar tudo numa Tupla chamada 'num'".
def maior(*num):
    print('-' * 40)
    print('Analisando os valores passados...')

    # Imprimo os valores bonitinho
    # (Você usou um loop for, perfeito)
    for n in num:
        print(f'{n}', end=' ')
    print(f'Foram informados {len(num)} valores ao todo.')

    # --- O PULO DO GATO (Achar o Maior) ---
    # Se a tupla não estiver vazia, uso max()
    if len(num) > 0:
        Maior = max(num)
        print(f'O maior valor informado foi {Maior}.')
    else:
        print('Nenhum valor foi informado.')
    print('-' * 40)


# --- Programa Principal ---
Numeros = []

# 2. Loop para pegar os números (Interativo)
while True:
    Numero = int(input('Digite um numero: '))
    Numeros.append(Numero)

    # Validação S/N
    while True:
        opcao = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
        if opcao == 'N' or opcao == 'S':
            break
        else:
            # (Corrigi o typo de 'opcção')
            print('Você digitou uma opção invalida. Tente novamente !')

    if opcao == 'N':
        print('Encerrando o programa...')
        time.sleep(0.3)
        break

# 3. A CHAMADA MÁGICA
#    Como 'Numeros' é uma LISTA, e a função espera VÁRIOS ITENS soltos,
#    eu uso o '*' antes da lista para "desempacotar" ela.
#    O Python pega [1, 2, 3] e transforma em (1, 2, 3).
maior(*Numeros)