"""
Exercício 089: Crie um programa que leia nome e duas notas de vários alunos
e guarde tudo em uma lista composta. No final, mostre um boletim contendo
a média de cada um e permita que o usuário possa mostrar as notas de
cada aluno individualmente.
"""

import time

Alunos = []

# 1. Loop de Cadastro
while True:
    Nome = str(input('Digite o Nome do Aluno: ')).strip().title()
    Nota1 = float(input('Informe a 1º Nota: '))
    Nota2 = float(input('Informe a 2º Nota: '))

    # Calculo a média
    Media = (Nota1 + Nota2) / 2

    # Adiciono na lista composta [Nome, [Notas], Media]
    Alunos.append([Nome, [Nota1, Nota2], Media])

    # Validação de continuar
    while True:
        opcao = str(input('Deseja continuar cadastrando Alunos? (S/N)')).strip().upper()[0]
        if opcao == 'S' or opcao == 'N':
            break
        else:
            print('Você digitou uma opção invalida. Tente novamente.!')

    if opcao == 'N':
        print('Finalizando...')
        time.sleep(0.6)
        break

# 2. Boletim (Tabela Formatada)
print('=' * 26)
print(f'{"No.":<4}{"NOME":<10}{"MÉDIA":>8}')
print('-' * 26)

for i, a in enumerate(Alunos):
    # i = índice, a = [Nome, [Notas], Media]
    print(f'{i:<4}{a[0]:<10}{a[2]:>8.1f}')

# 3. Loop de Busca Individual
while True:
    print('-' * 35)
    NumA = int(input('Mostrar notas de qual aluno? (999 interrompe): '))

    if NumA == 999:
        print('FINALIZANDO...')
        break

    # Checo se o índice existe
    if NumA <= len(Alunos) - 1:
        nome = Alunos[NumA][0]
        # Truque para limpar os colchetes das notas
        notas = str(Alunos[NumA][1])[1:-1]
        print(f'As notas de {nome} são: {notas}')
    else:
        print('ERRO! Índice de aluno inexistente. Tente de novo.')

print('<<< VOLTE SEMPRE >>>')