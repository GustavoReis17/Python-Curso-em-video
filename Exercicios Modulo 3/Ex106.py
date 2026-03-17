"""
Exercício 106: Sistema Interativo de Ajuda (Interactive Help)
(Versão "Cor Segura" - Texto do manual na cor padrão)
"""
from time import sleep

# 1. Tupla de Cores
c = (
    '\033[m',          # 0 - Sem cores (Limpa)
    '\033[0;30;41m',   # 1 - Vermelho (Erro/Saída)
    '\033[0;30;42m',   # 2 - Verde (Sucesso/Título)
    '\033[0;30;43m',   # 3 - Amarelo
    '\033[0;30;44m',   # 4 - Azul (Dentro da Ajuda)
    '\033[0;30;45m',   # 5 - Roxo
    '\033[m'           # 6 - (Tirei o branco invertido, deixei padrão)
)

def ajuda(com):
    # Título Azul para indicar que está carregando
    titulo(f'Acessando o manual do comando \'{com}\'', 4)

    # --- CORREÇÃO ---
    # Tirei o comando de cor c[6].
    # Agora ele vai imprimir o help() na cor normal do seu PyCharm/Terminal.
    print(c[0], end='')

    help(com)

    sleep(1)

def titulo(msg, cor=0):
    tam = len(msg) + 4
    print(c[cor], end='')
    print('~' * tam)
    print(f'  {msg}')
    print('~' * tam)
    print(c[0], end='') # Volta pra cor normal
    sleep(0.5)

# --- Programa Principal ---
comando = ''
while True:
    # Título Verde
    titulo('SISTEMA DE AJUDA PyHELP', 2)

    comando = str(input("Função ou Biblioteca > ")).strip()

    if comando.upper() == 'FIM':
        break
    else:
        ajuda(comando)

# Despedida Vermelha
titulo('ATÉ LOGO!', 1)