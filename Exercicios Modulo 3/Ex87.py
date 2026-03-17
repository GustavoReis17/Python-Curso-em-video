"""
Exercício 087: Aprimore o desafio 086 (Matriz 3x3),
mostrando no final:
A) A soma de todos os valores pares digitados.
B) A soma dos valores da terceira coluna.
C) O maior valor da segunda linha.
"""

# 1. O Pulo do Gato:
#    Eu começo UMA lista, que já tem TRÊS listas vazias dentro.
Numeros = [[], [], []]

# 2. Zerei meus acumuladores
SomaPares = 0
SomaColuna = 0

# --- Loop para LER os valores ---

# 3. Loop "de Fora" (controla a Linha: l = 0, 1, 2)
for l in range(0, 3):
    # 4. Loop "de Dentro" (controla a Coluna: c = 0, 1, 2)
    for c in range(0, 3):
        Valor = int(input(f'Digite um valor para a Posição [{l}][{c}]: '))

        # 5. Adicionei o 'Valor' na lista 'l' (0, 1 ou 2)
        Numeros[l].append(Valor)

        # --- Lógica do 087 (A: Soma dos Pares) ---
        # Eu já checo se o 'Valor' é par na hora que leio ele
        if Valor % 2 == 0:
            SomaPares += Valor

        # --- Lógica do 087 (B: Soma da 3ª Coluna) ---
        # (O 'c' controla a coluna. Se c == 2, é a terceira coluna)
        if c == 2:
            SomaColuna += Valor

# --- Loop para IMPRIMIR a matriz ---
print('=' * 21)
print(f'{"Matriz 3x3":^20}')
print('=' * 21)

for linha in Numeros:
    for Valor in linha:
        # (Usei :^5 para centralizar o print)
        print(f'[{Valor:^5}]', end='')
    print() # Pula a linha

# --- Impressão dos Resultados ---
print('=' * 21)
print(f'A soma dos Valores Pares: {SomaPares}')
print('-' * 40)
print(f'A soma dos Valores da 3ª Coluna: {SomaColuna}')
print('-' * 40)
# --- Lógica (C: Maior da 2ª Linha) ---
# (A 2ª linha é o índice [1]. Usei max() direto nela)
print(f'O maior valor da 2º Linha: {max(Numeros[1])}')
print('-' * 40)