"""
Exercício 079: Crie um programa onde o usuário possa digitar
vários valores numéricos e cadastre-os em uma lista.
Caso o número já exista lá dentro, ele não será adicionado.
No final, serão exibidos todos os valores únicos digitados,
em ordem crescente.
"""

import time

# 1. Comecei a minha lista vazia
Valores = list()

# 2. Loop "Mestre" (infinito)
while True:

    Valor = int(input('Digite um valor: '))

    # --- O Pulo do Gato (A Checagem) ---
    # Eu checo se o 'Valor' JÁ ESTÁ ('in') na lista.
    # Se ele 'not in' (não estiver), eu adiciono.
    if Valor not in Valores:
        Valores.append(Valor)
        print('Valor adicionado com sucesso!')
    else:
        # Se ele já estiver, eu aviso.
        print('Valor já adicionado na lista. Tente novamente.')

    # 3. "Mini-loop" de validação do [S/N] (esse a gente já domina)
    while True:
        opcao = str(input('Deseja continuar? (S/N)')).strip().upper()[0]

        #  A opção é válida se for 'S' OU 'N'
        if opcao == 'S' or opcao == 'N':
            # Pausa
            break
        else:
            # Avisa que foi digitado errado
            print('Você digitou uma opção invalida. Tente novamente.!')

    # 4. Condição de parada do Loop Mestre
    if opcao == 'N':
        print('Finalizando...')
        time.sleep(0.6)
        break

# --- Impressão Final ---

# 5. A Mágica da Ordenação:
#    Eu uso a função 'sorted()' para criar uma NOVA lista
#    chamada 'Crescente', com os números ordenados.
#    (A lista 'Valores' original continua na ordem que eu digitei)
Crescente = sorted(Valores)

print('=' * 40)
# (Seu 'for' com 'range(len())' funciona 100%!)
print(f'Os valores digitados são: ', end='')
for i in range(0, len(Valores)):
    print(Valores[i], end=' ')

print(f'\nOs valores digitados em Ordem Crescente: ', end='')
for i in range(0, len(Crescente)):
    print(Crescente[i], end=' ')

# (Corrigido! Usei '\n' para pular a linha ANTES dos '====')
print('\n' + '=' * 40)