"""
Exercício 086: Crie um programa que crie uma
matriz de dimensão 3x3 e preencha com valores
lidos pelo teclado. No final, mostre a matriz
na tela, com a formatação correta.
"""

# 1. O Pulo do Gato!
#    Eu começo UMA lista, que já tem TRÊS listas vazias dentro.
#    Numeros[0] = linha 0
#    Numeros[1] = linha 1
#    Numeros[2] = linha 2
Numeros = [[], [], []]

# --- Loop para LER os valores ---

# 2. Loop "de Fora" (controla a Linha: 0, 1, 2)
for c in range(0, 3):
    # 3. Loop "de Dentro" (controla a Coluna: 0, 1, 2)
    for i in range(0, 3):
        # Pedi o valor (ex: [0][0], [0][1], [0][2]...)
        Valor = int(input(f'Digite um valor para a Posição [{c}][{i}]: '))

        # 4. Adicionei o 'Valor' na lista 'c' (0, 1 ou 2)
        Numeros[c].append(Valor)

# --- Loop para IMPRIMIR a matriz ---
print('=' * 21)
print(f'{"Matriz 3x3":^20}')
print('=' * 21)

# 1. Loop "de Fora" (Pega cada LINHA pronta, ex: [1, 2, 3])
for linha in Numeros:
    # 2. Loop "de Dentro" (Pega cada VALOR dentro da linha)
    for Valor in linha:
        # 3. Imprimi o valor centralizado (:^5) em 5 espaços
        #    O 'end=""' NÃO deixa pular a linha.
        print(f'[{Valor:^5}]', end='')

    # 4. O "Pulo do Gato" da impressão:
    #    Quando o loop "de Dentro" acaba (imprimiu os 3 valores),
    #    eu dou um 'print()' VAZIO só para "bater o Enter"
    #    e pular para a próxima linha.
    print()

print('=' * 21)