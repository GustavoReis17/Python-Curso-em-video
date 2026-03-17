"""
Exercício 092: Crie um programa que leia nome, ano de nascimento
e carteira de trabalho e cadastre-o (com idade) em um dicionário.
Se por acaso a CTPS for diferente de ZERO, o dicionário receberá
também o ano de contratação e o salário.
Calcule e acrescente, além da idade, com quantos anos a pessoa vai se aposentar.
"""

import datetime

Trabalhador = {}

# 1. Entrada de Dados Básicos
Trabalhador['Nome'] = str(input('Digite o nome do trabalhador: ')).strip().title()
nascimento = int(input('Digite o ano de nascimento: '))
Trabalhador['Idade'] = datetime.date.today().year - nascimento
Trabalhador['Carteira de trabalho'] = int(input('Digite o numero da carteira de trabalho (0 se não tiver): '))

# 2. Se tiver CTPS, pego o resto e calculo a Aposentadoria
if Trabalhador['Carteira de trabalho'] != 0:
    Trabalhador['Ano de contratação'] = int(input('Digite o ano de contrato: '))
    Trabalhador['Salario'] = float(input('Digite o salario: '))

    # Aposentadoria = Idade + ((Contratação + 35) - Ano Atual)
    Trabalhador['Aposentadoria'] = Trabalhador['Idade'] + (
                (Trabalhador['Ano de contratação'] + 35) - datetime.date.today().year)

# --- SAÍDA DE DADOS ---
print('#' * 50)
print(f'{"Dados do Trabalhador":^40}')
print('#' * 50)

print(f'Nome: {Trabalhador["Nome"]}')
print(f'Idade: {Trabalhador["Idade"]} anos')

if Trabalhador['Carteira de trabalho'] != 0:
    print(f'CTPS: {Trabalhador["Carteira de trabalho"]}')
    print(f'Ano de contrato: {Trabalhador["Ano de contratação"]}')
    print(f'Salario: R$ {Trabalhador["Salario"]:.2f}')  # (Botei o .2f aqui)
    print('-' * 50)
    print(f'Aposentadoria: Com {Trabalhador["Aposentadoria"]} anos')
else:
    print('- Situação: Não possui vínculo empregatício.')
print('-' * 50)