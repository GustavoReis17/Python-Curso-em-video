"""
Exercício 102: Crie um programa que tenha uma função fatorial()
que receba dois parâmetros: o primeiro que indique o número a calcular
e outro chamado show, que será um valor lógico (opcional) indicando
se será mostrado ou não na tela o processo de cálculo do fatorial.
"""
from time import sleep


# 1. Definição da Função com Parâmetros Opcionais
#    'numero=1': Se não passar nada, calcula fatorial de 1.
#    'show=False': Se não passar nada, não mostra a conta (padrão).
def fatorial(numero=1, show=False):
    """
    -> Calcula o Fatorial de um número.
    :param numero: O número a ser calculado.
    :param show: (opcional) Mostrar ou não a conta.
    :return: O valor do Fatorial de um número n.
    """
    f = 1

    # 2. Loop Regressivo (do número até 1)
    for c in range(numero, 0, -1):

        # --- Lógica Visual (O Pulo do Gato) ---
        # Se show for True, eu mostro o passo a passo
        if show:
            print(c, end='', flush=True)  # flush=True força o print a aparecer na hora!

            if c > 1:
                print(' x ', end='', flush=True)
            else:
                print(' = ', end='', flush=True)

            # Pausa dramática para efeito visual
            sleep(0.5)

        # 3. O Cálculo (acontece sempre)
        f *= c

    # 4. Retorno do Resultado
    return f


# --- Programa Principal ---
print('=' * 50)
print(f'{"Realizando Fatorial":^50}')
print('=' * 50)

Num = int(input('Digite um numero para realizar o fatorial: '))

print('-' * 50)
# Teste 1: Chamada simples (show=False implícito)
# Mostra apenas o resultado final
print(fatorial(Num))

print('-' * 50)
# Teste 2: Chamada com visualização (show=True)
# Mostra a conta inteira e o resultado no final
print(fatorial(Num, show=True))