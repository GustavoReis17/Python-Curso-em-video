"""
Exercício 078: Faça um programa que leia 5 valores numéricos
e guarde-os em uma lista. No final, mostre qual foi o
maior e o menor valor digitado e as suas respectivas
posições na lista.
"""

# 1. O Pulo do Gato (Módulo 3)!
#    Eu comecei uma LISTA vazia (com 'list()' ou '[]')
Valores = list()

# 2. Criei o loop para rodar 5 vezes (0 a 4)
for c in range(0, 5):
    # 3. Usei o '.append()' para "adicionar"
    #    o número digitado no FINAL da lista 'Valores'
    Valores.append(int(input(f'Digite o {c}º valor: ')))

# 4. A Mágica das Listas:
#    Usei 'max(Valores)' para achar o Maior
Maior = max(Valores)
#    Usei 'min(Valores)' para achar o Menor
Menor = min(Valores)

print('=' * 43)

# 5. Para achar a posição, eu usei o '.index(Maior)'
#    (Ele acha o índice da PRIMEIRA vez que o 'Maior' aparece)
#    Somei +1 para mostrar a 'posição' (1-5) em vez do 'índice' (0-4)
print(f'O maior valor digitado foi {Maior} na posição {Valores.index(Maior)+1}')
print(f'O menor valor digitado foi {Menor} na posição {Valores.index(Menor)+1}')
print('=' * 43)