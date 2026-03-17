"""
Exercício 101: Crie um programa que tenha uma função chamada voto()
que vai receber como parâmetro o ano de nascimento de uma pessoa,
retornando um valor literal indicando se uma pessoa tem voto
NEGADO, OPCIONAL ou OBRIGATÓRIO nas eleições.
"""
from datetime import date


def voto(ano_nascimento):
    """
    -> Verifica a situação de voto de uma pessoa.
    :param ano_nascimento: Ano em que a pessoa nasceu.
    :return: Texto informando a idade e a situação (NEGADO, OPCIONAL, OBRIGATÓRIO).
    """

    # Calculo a idade
    atual = date.today().year
    idade = atual - ano_nascimento

    # --- LÓGICA DO VOTO ---

    # 1. Menor de 16: Não vota
    if idade < 16:
        return f'Com {idade} anos: NÃO VOTA.'

    # 2. Faixa Opcional (16-17 OU Acima de 65/70)
    # (O Guanabara costuma usar 65 ou 70 para idoso, ambos aceitáveis no exercício)
    elif (16 <= idade < 18) or (idade > 65):
        return f'Com {idade} anos: VOTO OPCIONAL.'

    # 3. O que sobrou (18 até 65): Obrigatório
    else:
        return f'Com {idade} anos: VOTO OBRIGATÓRIO.'


# --- Programa Principal ---
print('=' * 50)
print(f'{"Verificando voto":^50}')
print('=' * 50)

Ano = int(input('Digite o ano de nascimento: '))
print('-' * 50)

# Chamo a função e imprimo o RETORNO dela
print(voto(Ano))