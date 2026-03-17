"""
Exercício 103: Faça um programa que tenha uma função chamada ficha(),
que receba dois parâmetros opcionais: o nome de um jogador e quantos
gols ele marcou. O programa deverá conseguir mostrar a ficha do jogador,
mesmo que algum dado não tenha sido informado corretamente.
"""

def ficha(nome='<desconhecido>', gols=0):
    # Se o nome vier vazio (apertou enter), vira desconhecido
    if nome.strip() == '':
        nome = '<desconhecido>'
    return f'O jogador {nome} fez {gols} gol(s) no campeonato.'


# --- Programa Principal ---
print('=' * 50)
print(f'{"Ficha do Jogador":^50}')
print('=' * 50)

Nome = str(input('Nome do jogador: '))
Gols = str(input('Quantidade de gols: '))

# --- Validação dos Gols ---
if Gols.isnumeric():
    # A variável certa é 'Gols', e não 'g'
    Gols = int(Gols)
else:
    Gols = 0

print('-' * 50)
print(ficha(Nome, gols=Gols))