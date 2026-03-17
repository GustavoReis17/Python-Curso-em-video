"""
Exercício 104: Crie um programa que tenha a função leiaInt(),
que vai funcionar de forma semelhante à função input() do Python,
só que fazendo a validação para aceitar apenas um valor numérico.
Ex: n = leiaInt('Digite um n: ')
"""


def leiaInt(msg):
    ok = False
    valor = 0

    while True:
        # Leio como string (para não quebrar se digitar letras)
        n = str(input(msg))

        # Checo se é numérico
        if n.isnumeric():
            valor = int(n)
            ok = True  # Marquei que deu certo
        else:
            # (Botei uma cor vermelha de erro, estilo Guanabara!)
            print('\033[0;31mERRO! Digite um número inteiro válido.\033[m')

        # Se deu tudo certo, eu quebro o loop
        if ok:
            break

    return valor


# --- Programa Principal ---
n = leiaInt('Digite um número inteiro: ')
print(f'Você acabou de digitar o número {n}')