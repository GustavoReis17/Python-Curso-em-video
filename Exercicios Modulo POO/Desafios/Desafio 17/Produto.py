"""
Desafio 017: Etiqueta de Produto

Crie a classe Produto, onde podemos cadastrar nome e o preço[cite: 3].
Crie também um método que mostre uma etiqueta de preço do produto[cite: 3].
"""

# Importando bibliotecas para estilização no terminal.
# O 'Table' permite desenhar tabelas estruturadas e bonitas no console.
from rich import print
from rich.table import Table


# Definição da Classe: O molde para criar nossos produtos
class Produto:

    # Construtor: Inicializa os atributos do produto no momento da criação
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco

    # Método para gerar e exibir a etiqueta formatada
    def mostrar_etiqueta(self):
        # 1. Instanciamos um objeto Table da biblioteca rich, dando um título a ela
        etiqueta = Table(title='Etiqueta')

        # 2. Adicionamos as colunas da nossa tabela, já definindo o alinhamento centralizado
        etiqueta.add_column('[bold]Produto[/]', justify='center')
        etiqueta.add_column('[bold]Preco[/]', justify='center')

        # 3. Formatação do Preço:
        # - ':.2f' garante que o número tenha sempre 2 casas decimais (ex: 1500.00).
        # - '.replace(".", ",")' troca o ponto pela vírgula, no padrão brasileiro (ex: 1500,00).
        preco_formatado = f"R${self.preco:.2f}".replace('.', ',')

        # 4. Inserimos os dados reais (uma linha) na tabela com suas respectivas cores
        etiqueta.add_row(f'[bold red]{self.nome}[/]', f'[bold green]{preco_formatado}[/]')

        # 5. Imprimimos a tabela desenhada na tela
        print(etiqueta)


# ==========================================
# CÓDIGO DE TESTE (INSTANCIAÇÃO)
# ==========================================

# Criando o primeiro produto e chamando a sua etiqueta
prod = Produto('Amortecedor', 1500)
prod.mostrar_etiqueta()

# Criando o segundo produto e chamando a sua etiqueta
prod2 = Produto('porta', 10000)
prod2.mostrar_etiqueta()