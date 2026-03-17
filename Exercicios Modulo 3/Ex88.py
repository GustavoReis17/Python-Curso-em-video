"""
Exercício 088: Faça um programa que ajude um jogador da
MEGA SENA a criar palpites.O programa vai perguntar
quantos jogos serão gerados e vai sortear 6 números
entre 1 e 60 para cada jogo, cadastrando tudo
em uma lista composta.
"""
import random
import time

NumerosMega = []  # Lista principal (vai guardar os jogos)
DadosMega = []  # Lista temporária (para montar UM jogo)
QuantidadeMega = int(input('Digite a quantidade de Jogos que deseja fazer: '))

print('=' * 40)
print(f'{"SORTEANDO SEUS JOGOS":^40}')
print('=' * 40)

# 1. Loop "de Fora" (Controla a QUANTIDADE de jogos)
for c in range(0, QuantidadeMega):

    # --- O Pulo do Gato (O 'while' loop) ---
    # 2. Loop "de Dentro" (Controla os 6 NÚMEROS ÚNICOS)
    #    Eu uso 'while len(DadosMega) < 6'
    #    Ele roda até a lista temporária ter 6 itens.
    while len(DadosMega) < 6:
        # Sorteio o número
        Numero = random.randint(1, 60)

        # Eu SÓ adiciono na lista se ele NÃO ESTIVER ('not in') lá
        if Numero not in DadosMega:
            DadosMega.append(Numero)

    # 3. Quando o 'while' para, eu tenho 6 números únicos!

    # 4. (Meu Bônus!) Eu uso o .sort() para deixar o jogo bonito (ordem crescente)
    DadosMega.sort()

    # 5. Adiciono uma CÓPIA [:] do jogo na lista principal
    NumerosMega.append(DadosMega[:])

    # 6. LIMPO a lista temporária para o próximo jogo
    DadosMega.clear()

# 7. Loop de Impressão (o seu já estava perfeito!)
for c in range(0, QuantidadeMega):
    # (Usei f-string pra ficar mais limpo)
    print(f'Jogo {c + 1}º: {NumerosMega[c]}')
    time.sleep(1)  # Dou uma pausa

print('=' * 40)
print(f'{"BOA SORTE!":^40}')
print('=' * 40)