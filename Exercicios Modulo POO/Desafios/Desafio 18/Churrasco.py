# Importa a função 'print' modificada da biblioteca 'rich' (para aceitar cores)
from rich import print
# Importa a ferramenta 'Table' do 'rich', que serve para desenhar tabelas no terminal
from rich.table import Table


class Churrasco:
    """
    Classe responsável por gerenciar e calcular os custos e a quantidade
    de carne necessária para um evento de churrasco.
    """

    # O Método __init__ é o Construtor (o Molde). Ele roda automaticamente quando você cria o objeto.
    def __init__(self, titulo, pessoas):

        # --- 🛡️ BLINDAGEM E SEGURANÇA DE DADOS (Sanitização) ---

        # 1º Segurança: Verifica se o usuário não digitou texto ou número quebrado.
        # Se o tipo da variável 'pessoas' for diferente (!=) de inteiro (int)...
        if type(pessoas) != int:
            # O 'raise' é um grito de socorro do Python. Ele PARA o código imediatamente
            # e joga esse texto vermelho na tela para o usuário ver o erro.
            raise ValueError(f"O número de pessoas deve ser um valor inteiro. Você digitou: '{pessoas}'")

        # 2º Segurança: Verifica se o usuário digitou zero ou números negativos.
        if pessoas <= 0:
            # Novamente, paralisamos o sistema antes que ele faça cálculos errados.
            raise ValueError(f"Não existe churrasco fantasma! O número de pessoas ({pessoas}) deve ser maior que zero.")

        # --- 💾 MEMÓRIA DO OBJETO ---
        # Se o dado passou pelos seguranças acima, ele é salvo na memória (self) do objeto.
        self.titulo = titulo
        self.pessoas = pessoas

        # --- 🔒 REGRAS DE NEGÓCIO FIXAS ---
        # Essas variáveis nascem aqui dentro. O usuário não consegue alterá-las de fora.
        self.preco_carne = 82.40  # Preço fixo do KG da picanha
        self.consumo = 400  # Quantidade em gramas que cada pessoa come

    # Método de Ação: É a ferramenta que o robô usa para fazer os cálculos
    def analisar(self):

        # --- 🧮 MOTOR MATEMÁTICO ---
        # Busca na memória (self) quantas pessoas são e multiplica pelo consumo (400)
        total_carne = self.pessoas * self.consumo

        # Divide por 1000 porque o resultado acima sai em gramas, e queremos em Quilos
        carne_kg = total_carne / 1000

        # O preço total é a quantidade de KG multiplicada pelo preço fixo da carne
        preco = carne_kg * self.preco_carne

        # A vaquinha: pega o preço total e divide pela quantidade de pessoas
        preco_pessoa = preco / self.pessoas

        # --- 🎨 INTERFACE VISUAL (Criando a Tabela) ---
        # Cria a tabela e define o título dela puxando da memória (self.titulo)
        analise = Table(title=f'{self.titulo}')

        # Cria as 4 colunas da tabela, deixando o texto em negrito [bold] e centralizado ('center')
        analise.add_column('[bold]Quantidade de pessoas[/]', justify='center')
        analise.add_column('[bold]Quantidade de carne[/]', justify='center')
        analise.add_column('[bold]Custo total[/]', justify='center')
        analise.add_column('[bold]Custo por pessoas[/]', justify='center')

        # --- 💵 FORMATAÇÃO DE MOEDA ---
        # O ':.2f' garante que o número tenha sempre 2 casas decimais (Ex: 82.40)
        # O '.replace' troca o ponto americano pela vírgula brasileira na hora de exibir
        preco_formatado = f"R${preco:.2f}".replace('.', ',')
        preco_formatadoP = f"R${preco_pessoa:.2f}".replace('.', ',')

        # --- 🖨️ INJETANDO OS DADOS ---
        # Adiciona uma única linha na tabela, preenchendo as 4 colunas criadas acima.
        # Tudo em negrito e vermelho ([bold red])
        analise.add_row(
            f'[bold red]{self.pessoas}[/]',
            f'[bold red]{carne_kg} KG[/]',
            f'[bold red]{preco_formatado}[/]',
            f'[bold red]{preco_formatadoP}[/]'
        )

        # Finalmente, joga o desenho da tabela montada na tela do terminal
        print(analise)


# ==========================================
# --- 🎮 INICIANDO O SISTEMA (Execução) ---
# ==========================================

# Instanciando: Criamos um robô chamado 'c1' usando o molde 'Churrasco'
# Passamos o Título "Churrasco" e 12 pessoas válidas.
c1 = Churrasco('Churrasco', 12)

# Damos a ordem para o robô c1 usar a sua ferramenta 'analisar'
c1.analisar()