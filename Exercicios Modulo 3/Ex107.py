"""
Exercício 107: Crie um módulo chamado moeda.py que tenha as funções
incorporadas aumentar(), diminuir(), dobro() e metade().
Faça também um programa que importe esse módulo e use algumas dessas funções.
"""

# 1. O Pulo do Gato (Modularização)
#    Eu importo o meu arquivo 'Moeda.py' que está na mesma pasta.
#    Agora posso usar todas as funções que criei lá.
import Moeda

# Pedi o preço
Num = float(input('Digite o preço: R$ '))

print('-' * 50)

# --- Chamando as funções do Módulo ---

# 2. Metade e Dobro
#    Chamo Moeda.metade() passando o meu número.
#    O módulo calcula e me devolve o valor.
print(f'A metade de R${Num:.2F} é: R${Moeda.metade(Num):.2f}')
print('-' * 50)
print(f'O dobro de R${Num:.2F} é: R${Moeda.dobro(Num):.2f}')
print('-' * 50)

# 3. Aumentar e Diminuir (Com Taxa Personalizada!)
#    Aqui eu passo o valor (Num) E a porcentagem (10 ou 13).
#    Isso deixa meu código flexível para qualquer taxa.
print(f'O preço R${Num:.2f} Aumentado em 10% é: R${Moeda.aumentar(Num, 10):.2f}')
print('-' * 50)
print(f'O preço R${Num:.2f} Diminuido em 13% é: R${Moeda.diminuir(Num, 13):.2f}')
print('-' * 50)