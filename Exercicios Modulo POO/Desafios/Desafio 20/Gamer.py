# Importa a função 'print' modificada da biblioteca 'rich' (para aceitar cores)
from rich import print
# Importa a ferramenta 'Table' do 'rich', que serve para desenhar tabelas no terminal
from rich.table import Table


class Gamer:
    """
    Classe responsável por criar e gerenciar o perfil de um jogador,
    armazenando seu nome, nick e um inventário de jogos favoritos.
    """

    # O Método __init__ é o Construtor (o Molde). Ele roda assim que o jogador nasce.
    def __init__(self, nome, nick):
        # --- MEMÓRIA DO OBJETO ---
        self.nome = nome
        self.nick = nick

        # O inventário nasce como uma lista vazia ([]).
        # É a mochila do Gamer, pronta para receber os jogos depois.
        self.jogos = []

    # Método de Ação: A ponte para colocar um jogo dentro da mochila
    def adicionar_jogo(self, novo_jogo):
        # O .append() pega o 'novo_jogo' e joga lá pro final da lista 'self.jogos'
        self.jogos.append(novo_jogo)

    # Método de Visualização: Constrói e exibe a tabela no terminal
    def ficha(self):
        # 1. TRUQUE DA COLA: Transforma a lista ['A', 'B'] num texto limpo "A, B"
        jogos_formatados = ", ".join(self.jogos)

        # 2. INTERFACE VISUAL: Cria a tabela com o título dinâmico
        ficha = Table(title=f'Ficha do Jogador {self.nome}')

        # 3. CABEÇALHOS: Adiciona as 3 colunas em negrito e centralizadas
        ficha.add_column('[bold]Nome[/]', justify='center')
        ficha.add_column('[bold]Nick[/]', justify='center')
        ficha.add_column('[bold]Jogos Favoritos[/]', justify='center')

        # 4. INJETANDO OS DADOS: Preenche a linha com as variáveis (e as cores)
        # Repare que usamos a variável 'jogos_formatados' na última coluna!
        ficha.add_row(
            f'[bold green]{self.nome}[/]',
            f'[bold red]{self.nick}[/]',
            f'[bold yellow]{jogos_formatados}[/]'
        )

        # 5. EXIBIÇÃO: Imprime a tabela pronta na tela
        print(ficha)


# ==========================================
# --- 🎮 INICIANDO O SISTEMA (Execução) ---
# ==========================================

# 1. Instanciando: Criamos o objeto 'g1' passando o nome e o nick
g1 = Gamer('Magno', 'Magnata05')

# 2. Povoando o Inventário: Chamamos o método para adicionar um jogo de cada vez
g1.adicionar_jogo('LOL')
g1.adicionar_jogo('Arena')
g1.adicionar_jogo('TFT')
g1.adicionar_jogo('ARK')
g1.adicionar_jogo('Minecraft')

# 3. Exibição: Mandamos o robô imprimir a própria ficha formatada
g1.ficha()