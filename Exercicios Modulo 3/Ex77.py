"""
Exercício 077: Crie um programa que tenha uma tupla
com várias palavras (não usar acentos). Depois disso,
você deve mostrar, para cada palavra, quais são as suas vogais.
"""

# 1. Criei a Tupla com as palavras (em maiúscula)
Palavras = ('APRENDER', 'PROGRAMAR', 'LINGUAGEM', 'PYTHON', 'CURSO')
# Criei uma "Tupla" (na verdade uma string) só com as vogais
Vogais = 'AEIOU'

# --- O "Pulo do Gato" (Loop Aninhado) ---

# 1. Loop "de Fora" (O Pythonico)
#    Em vez de usar 'range(len())', eu pego a 'palavra' direto!
#    (Na 1ª volta, 'palavra' = 'APRENDER', na 2ª 'palavra' = 'PROGRAMAR'...)
for palavra in Palavras:
    # Eu imprimo a palavra da vez
    print(f'\nNa palavra {palavra}: ', end='')

    # 2. Loop "de Dentro"
    #    Agora eu entro DENTRO da 'palavra' (letra por letra)
    for letra in palavra:
        # Checo se a 'letra' (ex: 'A', 'P', 'R'...) está em 'Vogais'
        if letra in Vogais:
            # Se tiver, eu imprimo ela
            print(f'[{letra}] ', end='')