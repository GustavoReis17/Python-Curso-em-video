"""
Exercício 081: Crie um programa que vai ler vários números
e colocar em uma lista. Depois disso, mostre:
A) Quantos números foram digitados.
B) A lista de valores, ordenada de forma decrescente.
C) Se o valor 5 foi digitado e está ou não na lista.
"""

import time

Numeros = []  # Comecei a lista vazia

# Criei o loop "mestre" (infinito)
while True:
    Valor = int(input('Digite um valor: '))

    # Usei o .append() para adicionar o valor na lista
    Numeros.append(Valor)

    # Criei um "mini-loop" de validação [S/N]
    while True:
        opcao = str(input('Deseja continuar? (S/N)')).strip().upper()[0]
        # A opção é válida se for 'S' OU 'N'
        if opcao == 'S' or opcao == 'N':
            break
        else:
            # Se for inválido, o mini-loop repete
            print('Você digitou uma opção invalida. Tente novamente.!')

    # Condição de parada do loop "mestre"
    if opcao == 'N':
        print('Finalizando...')
        time.sleep(0.6)
        break

# --- Impressão Final (Fora do Loop) ---
print('=' * 50)
print(f'{"Lista finalizada com sucesso !":^40}')
print('=' * 50)

# A) Quantos números? Usei 'len()'
print(f'A quantidade de numeros digitados foi: {len(Numeros)}')
print('-' * 50)

# B) Ordem Decrescente
#    Usei a função 'sorted()' com 'reverse=True'
Decrescente = sorted(Numeros, reverse=True)
print(f'Os numeros em ordem decrescente: ', end=' ')
# Usei o 'for' direto na lista, que é mais limpo
for i in Decrescente:
    print(f'{i}', end=' ')

print('\n' + '-' * 50)

# C) Checando o 5
#    Usei o 'in' para checar se o 5 está na lista
if 5 in Numeros:
    print('Sim, o 5 está na lista!')
else:
    print('Não, o 5 não está na lista.')
print('-' * 50)