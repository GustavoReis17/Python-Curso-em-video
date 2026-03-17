"""
Exercício 076: Crie um programa que tenha uma tupla única
com nomes de produtos e seus respectivos preços, na sequência.
No final, mostre uma listagem de preços,
organizando os dados em forma tabular.
"""

# Criei a Tupla única, misturando string (nome) e float (preço)
Produtos = ('Lápis', 1.75,
            'Borracha', 2.00,
            'Caderno', 15.90,
            'Estojo', 25.00,
            'Mochila', 120.35)

# Fiz um cabeçalho para a "tabela"
print('=' * 40)
print(f'{"LISTAGEM DE PREÇOS":^40}')  # :^40 centraliza o texto
print('=' * 40)

# --- O Pulo do Gato (O 'for' com range()) ---
# Eu não podia usar 'for p in Produtos:', porque tá misturado.
# O truque foi usar o 'range' para pular de 2 em 2 nos ÍNDICES.
# len(Produtos) dá 10. range(0, 10, 2) faz o 'c' valer 0, 2, 4, 6, 8.
for c in range(0, len(Produtos), 2):
    # --- A Mágica do Alinhamento ---
    # {Produtos[c]:.<30} -> Alinha o nome à esquerda ( < )
    #                        com 30 espaços e preenche com ( . )
    # {Produtos[c+1]:>7.2f} -> Alinha o preço à direita ( > )
    #                        com 7 espaços e formata com 2 casas ( .2f )
    print(f'{Produtos[c]:.<30}R$ {Produtos[c + 1]:>7.2f}')

print('=' * 40)