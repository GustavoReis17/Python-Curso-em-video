"""
Exercício 109: Modifique as funções que foram criadas no desafio 107
para que elas aceitem um parâmetro a mais, informando se o valor
retornado por elas vai ser ou não formatado pela função moeda(),
desenvolvida no desafio 108.
"""

import Moeda

Num = float(input('Digite o preço: R$ '))

print('-' * 50)

# 1. Metade (Com Formatação)
#    Passo 'True' para avisar ao módulo que quero o retorno já formatado.
print(f'A metade de {Moeda.moeda(Num)} é: {Moeda.metade(Num, True)}')

print('-' * 50)

# 2. Dobro (Com Formatação)
print(f'O dobro de {Moeda.moeda(Num)} é: {Moeda.dobro(Num, True)}')

print('-' * 50)

# 3. Aumentar 10% (Com Formatação)
print(f'O preço {Moeda.moeda(Num)} Aumentado em 10% é: {Moeda.aumentar(Num, 10, True)}')

print('-' * 50)

# 4. Diminuir 13% (Com Formatação)
print(f'O preço {Moeda.moeda(Num)} Diminuido em 13% é: {Moeda.diminuir(Num, 13, True)}')

print('-' * 50)