"""
Exercício 108: Adapte o código do desafio 107, criando uma função
adicional chamada moeda() que consiga mostrar os números como um
valor monetário formatado.
"""

import Moeda

Num = float(input('Digite o preço: R$ '))

print('-' * 50)

# 1. Metade (Formatada)
#    A lógica é: Calcula -> Formata -> Mostra
print(f'A metade de {Moeda.moeda(Num)} é: {Moeda.moeda(Moeda.metade(Num))}')

print('-' * 50)

# 2. Dobro (Formatada)
print(f'O dobro de {Moeda.moeda(Num)} é: {Moeda.moeda(Moeda.dobro(Num))}')

print('-' * 50)

# 3. Aumentar 10% (Formatada)
#    Passo o valor, a taxa, e embrulho tudo no moeda()
print(f'O preço {Moeda.moeda(Num)} Aumentado em 10% é: {Moeda.moeda(Moeda.aumentar(Num, 10))}')

print('-' * 50)

# 4. Diminuir 13% (Formatada)
print(f'O preço {Moeda.moeda(Num)} Diminuido em 13% é: {Moeda.moeda(Moeda.diminuir(Num, 13))}')

print('-' * 50)