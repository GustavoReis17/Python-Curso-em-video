"""
Exercício 082: Crie um programa que vai ler vários números
e colocar em uma lista. Depois disso, crie duas listas
extras que vão conter apenas os valores pares e os valores
ímpares digitados, respectivamente. Ao final, mostre o
conteúdo das três listas geradas.
"""

import time  # (Você importou, mas acabou não usando, tudo bem!)

# 1. O Pulo do Gato:
#    Eu comecei com TRÊS listas vazias.
Numeros = []
Pares = []
Impares = []

# 2. Loop "Mestre" (infinito)
while True:
    Valor = int(input('Digite um valor: '))

    # 3. Eu adiciono o valor na lista PRINCIPAL
    Numeros.append(Valor)

    # --- A Lógica da Separação ---
    # 4. Eu checo se o valor é Par
    if Valor % 2 == 0:
        # Se for, adiciono na lista de Pares
        Pares.append(Valor)
    # 5. Eu checo se o valor é Ímpar
    #    (Eu podia usar 'else:', mas 'if ... == 1' também é perfeito)
    if Valor % 2 == 1:
        # Se for, adiciono na lista de Ímpares
        Impares.append(Valor)

    # 6. "Mini-loop" de validação [S/N] (já dominado)
    while True:
        opcao = str(input('Deseja continuar? (S/N)')).strip().upper()[0]
        if opcao == 'S' or opcao == 'N':
            break
        else:
            print('Você digitou uma opção invalida. Tente novamente.!')

    # 7. Condição de parada do loop "mestre"
    if opcao == 'N':
        print('Finalizando...')
        time.sleep(0.6)
        break

# --- Impressão Final ---
print('=' * 50)
print(f'{"Listas finalizadas com sucesso !":^40}')
print('=' * 50)

# Imprimi a lista completa
print('Lista Original: ')
for i in Numeros:
    print(f'{i}', end=' ')
print('\n' + '-' * 30)

# Imprimi só a de pares
print('Lista dos Pares: ')
for c in Pares:
    print(f'{c}', end=' ')
print('\n' + '-' * 30)

# Imprimi só a de ímpares
print('Lista dos Impares: ')
for n in Impares:
    print(f'{n}', end=' ')
print('\n' + '-' * 30)