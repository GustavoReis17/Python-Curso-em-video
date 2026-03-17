"""
Exercício 093: Crie um programa que gerencie o aproveitamento de
um jogador de futebol. O programa vai ler o nome do jogador e
quantas partidas ele jogou. Depois vai ler a quantidade de gols
feitos em cada partida. No final, tudo isso será guardado em um
dicionário, incluindo o total de gols feitos durante o campeonato.
"""

Jogador = {}
Gols = []

# 1. Leitura dos Dados
Jogador['Nome'] = input('Digite o nome do jogador: ').strip().title()
partidas = int(input(f'Quantas partidas {Jogador["Nome"]} jogou? ')) # (Tirei do dicionário, só pra usar no for)

# 2. Loop dos Gols
for g in range(partidas):
    # (Usei g+1 pro usuário ver "1ª partida" em vez de "0ª")
    Gol = int(input(f'   Quantos gols na partida {g+1}? '))
    Gols.append(Gol)

# 3. Guardando no Dicionário (O Pulo do Gato!)
Jogador['Gols'] = Gols[:] # ([:] é o copy de lista, funciona igual!)
Jogador['Total'] = sum(Gols)

# --- RELATÓRIO FINAL BONITÃO ---
print('=' * 50)
print(f'{"RELATÓRIO DE APROVEITAMENTO":^50}')
print('=' * 50)

# A) Dados Gerais
print(f'Nome do Jogador: {Jogador["Nome"]}')
print(f'Gols por Partida: {Jogador["Gols"]}') # (Mostra a lista crua, se quiser)
print(f'Total de Gols: {Jogador["Total"]}')
print('-' * 50)

# B) Detalhe por Partida (Aqui é o que você queria arrumar!)
print(f'O jogador {Jogador["Nome"]} jogou {len(Jogador["Gols"])} partidas.')

# Faço um loop na lista de gols que está DENTRO do dicionário
for i, v in enumerate(Jogador['Gols']):
    print(f'    => Na partida {i+1}, fez {v} gols.')

print(f'Foi um total de {Jogador["Total"]} gols.')
print('=' * 50)