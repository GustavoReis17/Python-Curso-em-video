"""
Exercício 095: Aprimore o desafio 093 para que ele funcione
com vários jogadores, incluindo um sistema de visualização
de detalhes do aproveitamento de cada jogador.
"""

import time

Jogador = {}
Gols = []
Time = []  # Lista principal que vai guardar todos os dicionários

print('#' * 40)
print(f'{"Cadastro dos Jogadores":^40}')
print('#' * 40)

# --- PARTE 1: CADASTRO ---
while True:
    Jogador.clear()  # Limpo o dicionário para o próximo jogador
    Jogador['Nome'] = str(input('Digite o nome do jogador: ')).strip().title()
    Partidas = int(input(f'Quantas partidas {Jogador["Nome"]} jogou? '))

    # Leitura dos gols
    Gols.clear()  # Limpo a lista de gols
    for g in range(Partidas):
        Gol = int(input(f'Quantos gols na partida {g + 1}? '))
        Gols.append(Gol)

    # Montagem do Dicionário
    Jogador['Gols'] = Gols[:]  # Cópia da lista de gols
    Jogador['Total'] = sum(Gols)  # Soma total

    # Adiciono o Jogador na lista Time (com .copy())
    Time.append(Jogador.copy())

    # Validação S/N
    while True:
        opcao = str(input('Deseja continuar? [S/N] ')).strip().upper()[0]
        if opcao == 'S' or opcao == 'N':
            break
        else:
            print('Opção invalida. Tente novamente !!')

    if opcao == 'N':
        print('Finalizando...')
        time.sleep(0.4)
        break
    print('-' * 40)

# --- PARTE 2: TABELA GERAL ---
print('#' * 40)
print(f'{"Aproveitamento dos Jogadores":^40}')
print('#' * 40)
print('=' * 60)
print(f'{"cod ":<4}{"NOME":<20}{"GOLS":<25}{"TOTAL":<5}')
print('-' * 60)

# Loop com enumerate para mostrar o código
for i, p in enumerate(Time):
    # (i+1 para mostrar código 1 em vez de 0)
    print(f'{i + 1:>3} {p["Nome"]:<20}{str(p["Gols"]):<25}{p["Total"]:<5}')
print('-' * 60)

# --- PARTE 3: BUSCA INDIVIDUAL ---
while True:
    Busca = int(input('Mostrar dados de qual jogador? (999 para parar) '))

    if Busca == 999:
        break

    # Lógica de Proteção de Índice
    # (Como mostrei código 1, o índice real é Busca - 1)
    if (Busca - 1) >= 0 and (Busca - 1) < len(Time):
        jogador_escolhido = Time[Busca - 1]
        print(f' -- LEVANTAMENTO DO JOGADOR {jogador_escolhido["Nome"]}:')

        # Loop detalhado dos gols
        for i, g in enumerate(jogador_escolhido['Gols']):
            print(f'    No jogo {i + 1} ele fez {g} gols.')
            time.sleep(0.3)
        print('-' * 60)
    else:
        print(f'ERRO! Não existe jogador com código {Busca}!')

print('<< VOLTE SEMPRE >>')