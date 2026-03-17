"""
Exercício 098: Faça um programa que tenha uma função chamada contador(),
que receba três parâmetros: início, fim e passo.
Sua função tem que realizar três contagens através da função criada:
a) De 1 até 10, de 1 em 1
b) De 10 até 0, de 2 em 2
c) Uma contagem personalizada
"""
import time


def contador(i, f, p):
    print('-=' * 20)
    print(f'Contagem de {i} até {f} de {p} em {p}')
    time.sleep(1.5)  # Um charme

    # --- TRATAMENTO DE ERROS (O Pulo do Gato) ---

    # 1. Passo Zero não pode. Se for 0, vira 1.
    if p == 0:
        p = 1

    # 2. Passo Negativo. Se o usuário digitar -2, eu transformo em 2.
    #    (Vou decidir o sinal lá embaixo na lógica)
    if p < 0:
        p *= -1

    # --- LÓGICA DA CONTAGEM ---

    # Caso 1: Contagem Crescente (Início menor que Fim)
    if i < f:
        cont = i
        # No range crescente, o fim é excludente, então preciso ir até f + 1
        while cont <= f:
            print(f'{cont} ', end='', flush=True)  # flush=True ajuda o sleep funcionar
            time.sleep(0.3)
            cont += p

    # Caso 2: Contagem Regressiva (Início maior que Fim)
    else:
        cont = i
        # No range regressivo, preciso subtrair
        while cont >= f:
            print(f'{cont} ', end='', flush=True)
            time.sleep(0.3)
            cont -= p  # Subtraio o passo

    print('FIM!')


# --- Programa Principal ---

# a) De 1 a 10 de 1 em 1
contador(1, 10, 1)

# b) De 10 a 0 de 2 em 2
contador(10, 0, 2)  # (Note que eu passo 2 positivo, a função se vira!)

# c) Personalizado
print('-=' * 20)
print('Agora é sua vez de personalizar a contagem!')
ini = int(input('Início: '))
fim = int(input('Fim:    '))
pas = int(input('Passo:  '))

contador(ini, fim, pas)