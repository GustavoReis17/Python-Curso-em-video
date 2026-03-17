"""
Exercício 110: Adicione ao módulo moeda.py criado nos desafios anteriores,
uma função chamada resumo(), que mostre na tela algumas informações geradas
pelas funções que já temos no módulo criado até aqui.
"""

import Moeda

# Leitura do preço
p = float(input('Digite o preço: R$ '))

# A "Função Chefe" que faz tudo:
# Ela calcula, formata e imprime o relatório completo.
Moeda.resumo(p, 20, 12)