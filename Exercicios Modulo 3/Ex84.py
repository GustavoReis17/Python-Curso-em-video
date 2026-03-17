"""
Exercício 084: Faça um programa que leia nome e peso de
várias pessoas, guardando tudo em uma lista. No final, mostre:
A) Quantas pessoas foram cadastradas.
B) Uma listagem com as pessoas mais pesadas.
C) Uma listagem com as pessoas mais leves.
"""

import time

# --- O Pulo do Gato (Listas Temporárias) ---
# Eu precisei de uma lista 'temporária' (Dados) para ler cada pessoa,
# uma 'principal' (Pessoas) para guardar [Nome, Peso],
# e uma 'Pesos' só para os valores de max/min.
Dados = []
Pessoas = []
Pesos = []
while True:

    # 1. Leio os dados para a lista temporária
    Dados.append(str(input('Nome: ')).strip().title())
    Dados.append(float(input('Peso: ')))

    # 2. Adiciono uma CÓPIA [:] dos 'Dados' na lista 'Pessoas'
    #    (Se eu não usasse o '[:]', as listas ficariam "ligadas" e daria erro)
    Pessoas.append(Dados[:])

    # 3. Adiciono SÓ o peso na lista 'Pesos'
    Pesos.append(Dados[:][1]) 

    # 4. LIMPO a lista temporária para a próxima pessoa
    Dados.clear()

    # 5. O "mini-loop" de validação [S/N] (já dominado)
    while True:
        opcao = str(input('Deseja continuar? (S/N)')).strip().upper()[0]
        if opcao == 'S' or opcao == 'N':
            break
        else:
            print('Você digitou uma opção invalida. Tente novamente.!')

    # 6. Condição de parada do loop "mestre"
    if opcao == 'N':
        print('Finalizando...')
        time.sleep(0.6)
        break

# --- Impressão Final (Fora do Loop) ---
print('=' * 70)
print(f'{"Lista finalizada com sucesso !":^70}')
print('=' * 70)

# A) Quantidade de Pessoas
print(f' A quantidade de pessoas cadastradas foi: {len(Pessoas)} Pessoas !!')
print('-' * 70)

# B) Pessoas mais Pesadas
print('Pessoas mais pesadas: ', end='')
# Eu varro a lista 'Pessoas' (que tem [Nome, Peso])
for i in Pessoas:
    # Eu comparo o peso (i[1]) com o 'max(Pesos)'
    # (max() na lista 'Pesos' que eu criei só pra isso)
    if i[1] == max(Pesos):
        # Se for igual, eu imprimo o nome (i[0]) e o peso (i[1])
        print(f'{i[0]} ', end='')
        print(f'com {i[1]:.2f} KG ', end='')

print('\n' + '-' * 70)

# C) Pessoas mais Leves (mesma lógica)
print('Pessoas mais Leves: ', end='')
for c in Pessoas:
    if c[1] == min(Pesos):
        print(f'{c[0]} ', end='')
        print(f'com {c[1]:.2f} KG ', end='')
print('\n' + '-' * 70)