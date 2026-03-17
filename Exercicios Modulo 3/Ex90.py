"""
Exercício 090: Faça um programa que leia nome e média de um aluno,
guardando também a situação em um dicionário. No final, mostre
o conteúdo da estrutura na tela.
"""

# 1. O Pulo do Gato (Criando o Dicionário)
#    Eu usei chaves {} para iniciar um dicionário vazio.
Aluno = {}

# 2. Preenchendo os dados
#    Diferente da lista (que usa .append), no dicionário
#    eu crio a "chave" na hora que atribuo o valor.
#    (O str() é opcional no input, mas não atrapalha)
Aluno['Nome'] = str(input('Digite o nome do aluno: ')).strip().title()
Aluno['Media'] = float(input(f'Digite a media de {Aluno["Nome"]}: '))

# 3. Lógica da Situação
#    Eu calculo a situação e já guardo ela dentro do dicionário também!
if Aluno['Media'] >= 7:
    Aluno['Situacao'] = 'Aprovado'
else:
    Aluno['Situacao'] = 'Reprovado'

# 4. Mostrando os resultados
print('=' * 30)
# Acessando cada valor pela sua CHAVE (Nome, Media, Situacao)
print(f'O nome do aluno é: {Aluno["Nome"]}')
print('-' * 30)
print(f'A Média é igual a {Aluno["Media"]}')
print('-' * 30)
print(f'A Situação do aluno: {Aluno["Situacao"]}')