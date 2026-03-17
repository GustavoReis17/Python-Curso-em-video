"""
Exercício 097: Faça um programa que tenha uma função chamada escreva(),
que receba um texto qualquer como parâmetro e mostre uma mensagem com
tamanho adaptável.
Ex: escreva('Olá, Mundo!')
Saída:
~~~~~~~~~~~~~
 Olá, Mundo!
~~~~~~~~~~~~~
"""


# 1. Definição da Função
def mensagem(txt):
    # --- O Pulo do Gato (Tamanho Adaptável) ---
    # Eu calculo o tamanho da frase e adiciono uma margem (+4)
    # Assim a linha sempre fica maior que o texto.
    Tam = len(txt) + 4

    print('-' * Tam)

    # --- O Pulo do Gato (Centralização) ---
    # :^ -> Centralizar
    # {Tam} -> O tamanho total que eu calculei
    # Isso faz o texto ficar sempre no meio das linhas!
    print(f'{txt:^{Tam}}')

    print('-' * Tam)


# --- Programa Principal ---
Msg = str(input('Digite sua mensagem: ')).strip().title()

# Chamada da função
mensagem(Msg)