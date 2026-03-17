"""
Exercício 112: Dentro do pacote utilidadesCeV que criamos no desafio 111,
temos um módulo chamado dado. Crie uma função chamada leiaDinheiro()
que seja capaz de funcionar como a função input(), mas com uma validação
de dados para aceitar apenas valores que seja monetários.
"""

# Importei os módulos que estão dentro do meu pacote 'utilidadesCeV'
# (Lembre-se: o padrão Python é nomes minúsculos: 'moeda' e 'dado')
from utilidadesCeV import moeda, dado

# 1. Leitura com Validação
#    Chamo a função leiaDinheiro() que está no pacote 'dado'.
#    Ela vai "prender" o usuário até ele digitar um valor válido (ex: 50,00).
p = dado.leiaDinheiro('Digite o preço: R$ ')

# 2. Exibição do Resumo
#    Chamo a função resumo() que está no pacote 'moeda'.
#    Ela vai mostrar a tabela formatada com aumentos e reduções.
moeda.resumo(p, 35, 22)