"""
Exercício 096: Faça um programa que tenha uma função chamada área(),
que receba as dimensões de um terreno retangular (largura e comprimento)
e mostre a área do terreno.
"""

# 1. O Pulo do Gato (Definindo a Função)
#    Aqui eu CRIO o comando 'area', mas ele não roda agora.
#    Ele fica esperando eu chamar.
#    'larg' e 'comp' são os PARÂMETROS (as variáveis locais da função).
def area(larg, comp):
    a = larg * comp
    print('=' * 60)
    print(f'Seu terreno {larg} x {comp} é de {a:.2f} M²')
    print('=' * 60)

# --- Programa Principal (Main) ---
# 2. Aqui o código começa a rodar de verdade.
print('-' * 22)
print(' Controle de Terrenos')
print('-' * 22)

Largura = float(input('Digite a largura do seu terreno (m): '))
Comprimento = float(input('Digite o comprimento do seu terreno (m): '))

# 3. A Chamada da Função
#    Eu mando as variáveis que peguei (Largura, Comprimento)
#    para dentro da função 'area'.
area(Largura, Comprimento)