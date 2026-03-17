"""
Exercício 091: Crie um programa onde 4 jogadores joguem um
dado e tenham resultados aleatórios. Guarde esses resultados
em um dicionário. No final, coloque esse dicionário em ordem,
sabendo que o vencedor tirou o maior número no dado.
"""

import random
from operator import itemgetter  # Importei a ferramenta de ordenação
import time

# Criei um dicionário temporário e a lista principal
Jogadores = {}
Lista_Jogadores = []

print('#' * 50)
print(f'{"SORTEANDO SEUS DADOS":^40}')
print('#' * 50)

# 1. Loop de Sorteio
for i in range(0, 4):
    # Preencho o dicionário temporário
    Jogadores['Nome'] = (f'Jogador {i + 1}')
    Jogadores['Dado'] = random.randint(1, 6)

    # Pausa para dar emoção
    time.sleep(1)

    # --- O PULO DO GATO (Estrutura de Dados) ---
    # Eu guardo uma CÓPIA do dicionário dentro da lista.
    # Minha lista fica assim: [{'Nome':'Jog1', 'Dado':5}, {'Nome':'Jog2'...]
    Lista_Jogadores.append(Jogadores.copy())

    # (Ajustei as aspas aqui para garantir compatibilidade)
    print(f"O {Jogadores['Nome']} tirou {Jogadores['Dado']}")

# 2. A Mágica da Ordenação com Dicionários
#    Como eu tenho uma LISTA de dicionários, eu uso o .sort()
#    O 'key=itemgetter('Dado')' diz: "Ordene usando o valor da chave 'Dado' como critério"
Lista_Jogadores.sort(key=itemgetter('Dado'), reverse=True)

print('=' * 50)
print(f'{"Ranking":^40}')
print('=' * 50)

# 3. Loop do Ranking
#    Uso o enumerate para pegar a posição (i) e o dicionário do jogador (v)
for i, v in enumerate(Lista_Jogadores):
    # Como 'v' ainda é um dicionário, posso chamar pelo nome da chave!
    print(f'{i + 1}ºLugar ->   {v["Nome"]}: {v["Dado"]}')
    time.sleep(0.5)
print()