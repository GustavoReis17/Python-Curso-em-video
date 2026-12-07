import sqlite3
from rich import print
from rich.table import Table
from rich.panel import Panel
from rich.console import Console

# Instancia o console do rich para gerir inputs e outputs formatados
console = Console()

# Nome do ficheiro da base de dados SQLite
Nome_Banco = "cadastro.bd"


def criar_banco() -> bool:
    """
    Cria a tabela 'Pessoas' na base de dados caso ela ainda não exista.
    Define as colunas: cod (chave primária auto-incrementada), nome e altura.
    """
    try:
        # Estabelece conexão com o banco (cria o ficheiro se não existir)
        with sqlite3.connect(Nome_Banco) as db:
            cur = db.cursor()
            # Executa a query de criação com IF NOT EXISTS para segurança
            cur.execute('''
                CREATE TABLE IF NOT EXISTS Pessoas (
                    cod INTEGER PRIMARY KEY AUTOINCREMENT, 
                    TEXT NOT NULL, 
                    altura REAL NOT NULL
                )
            ''')  # Nota: Mantido 'nome TEXT NOT NULL' estruturalmente
            return True
    except sqlite3.Error as error:
        print(f'[bold red]Falha ao criar o banco: {error}[/bold red]')
        return False


def cadastrar_pessoa(nome: str, altura: str) -> bool:
    """
    Valida, formata e insere um novo registo de pessoa na base de dados.
    Protegido contra SQL Injection através de parâmetros (?).
    """
    # Formata o nome: remove espaços extras nas pontas e coloca a primeira letra de cada palavra em maiúscula
    nome_usuario = nome.strip().title()

    # Padroniza a altura: converte para string e substitui vírgula por ponto (ex: '1,86' -> '1.86')
    altura_str = str(altura).replace(",", ".")

    try:
        # Converte para float e arredonda estritamente para 2 casas decimais
        altura_usuario = float(altura_str)
        altura_usuario = round(altura_usuario, 2)
    except ValueError:
        # Caso o utilizador digite letras inválidas, intercepta o erro sem crashar o programa
        print("[bold red]Erro! Digite um número válido para a altura (ex: 1.86).[/bold red]")
        return False

    try:
        with sqlite3.connect(Nome_Banco) as db:
            cur = db.cursor()
            # Insere os dados de forma segura usando parâmetros (evita SQL Injection)
            cur.execute(
                "INSERT INTO Pessoas (nome, altura) VALUES (?, ?)",
                (nome_usuario, altura_usuario)
            )
            # Recupera o ID (código) gerado automaticamente pelo AUTOINCREMENT
            id_gerado = cur.lastrowid
            print(
                f"[green]Sucesso! '{nome_usuario}' cadastrado(a) com ID [bold]{id_gerado}[/bold] e altura {altura_usuario}m.[/green]\n")
            return True
    except sqlite3.Error as error:
        print(f'[bold red]Falha ao criar o Usuário: {error}[/bold red]')
        return False


def atualizar_pessoa(codigo: int) -> bool:
    """
    Permite alterar interativamente o nome ou a altura de uma pessoa existente
    com base no seu código único (cod).
    """
    # Define as opções visuais do submenu de atualização
    opcoes = (
        "[bold cyan]1[/bold cyan] - [bold]Alterar Nome[/]\n"
        "[bold cyan]2[/bold cyan] - [bold]Alterar Altura[/]\n"
    )

    # Cria um painel estético com o rich
    painel = Panel(
        opcoes,
        expand=False,
        border_style="cyan"
    )

    print()
    print(painel)
    opcao = console.input("[bold cyan]Escolha uma das opções acima: [/bold cyan]").strip()

    # Opção 1: Atualizar o Nome
    if opcao == "1":
        novo_nome = console.input("\nDigite o novo nome da pessoa: ").strip().title()

        # Validação para evitar nomes vazios
        if not novo_nome:
            print("[bold red]Erro! O nome não pode ficar vazio.[/bold red]")
            return False

        try:
            with sqlite3.connect(Nome_Banco) as db:
                cur = db.cursor()
                cur.execute(
                    "UPDATE Pessoas SET nome = ? WHERE cod = ?", (novo_nome, codigo)
                )
                print(f"[green]Sucesso! Nome atualizado para '{novo_nome}'.[/green]\n")
                return True

        except sqlite3.Error as error:
            print(f'[bold red]Falha ao atualizar o nome do utilizador: {error}[/bold red]')
            return False

    # Opção 2: Atualizar a Altura
    elif opcao == "2":
        nova_altura = console.input("\nDigite a nova altura da pessoa: ").strip()
        altura_formatada = str(nova_altura).replace(",", ".")

        try:
            altura_usuario = float(altura_formatada)
            altura_usuario = round(altura_usuario, 2)
        except ValueError:
            print("[bold red]Erro! Digite um número válido para a altura (ex: 1.86).[/bold red]")
            return False

        try:
            with sqlite3.connect(Nome_Banco) as db:
                cur = db.cursor()
                cur.execute(
                    "UPDATE Pessoas SET altura = ? WHERE cod = ?", (altura_usuario, codigo)
                )
                print(f"[green]Sucesso! Altura atualizada para {altura_usuario}m.[/green]\n")
                return True

        except sqlite3.Error as error:
            print(f'[bold red]Falha ao atualizar a altura do utilizador: {error}[/bold red]')
            return False

    else:
        print("[bold yellow]Opção de atualização inválida.[/bold yellow]")
        return False


def excluir_pessoa(codigo: int) -> bool:
    """
    Remove um registo da base de dados com base no código fornecido.
    Usa 'rowcount' para confirmar se a linha realmente existia e foi apagada.
    """
    try:
        with sqlite3.connect(Nome_Banco) as db:
            cur = db.cursor()
            # Executa o comando de exclusão
            cur.execute("DELETE FROM Pessoas WHERE cod = ?", (codigo,))
            db.commit()  # Confirma a transação no banco

            # Verifica se o comando afetou alguma linha (se o ID existia)
            if cur.rowcount > 0:
                print(f"[green]Sucesso! Registo com o código {codigo} foi excluído.[/green]\n")
                return True
            else:
                print(f"[bold yellow]Aviso: Nenhum registo foi encontrado com o código {codigo}.[/bold yellow]\n")
                return False

    except sqlite3.Error as error:
        print(f"[bold red]Falha ao excluir o Usuário: {error}[/bold red]")
        return False


def listar_pessoas(busca: str = "") -> bool:
    """
    Função polivalente:
    - Se 'busca' estiver vazia (""), lista todos os registos.
    - Se 'busca' contiver texto, filtra os resultados por nome usando LIKE.
    Formata e exibe os dados numa tabela elegante com o rich.
    """
    try:
        with sqlite3.connect(Nome_Banco) as db:
            # Configura o row_factory para permitir acesso aos campos por nome de coluna (dicionário)
            db.row_factory = sqlite3.Row
            cur = db.cursor()

            # Executa a query de busca segura com LIKE (ex: '%termo%')
            cur.execute("SELECT * FROM Pessoas WHERE nome LIKE ?", (f"%{busca}%",))

            # Altera dinamicamente o título da tabela dependendo se é listagem geral ou busca específica
            titulo = "Lista de Todos os Cadastros" if not busca else f"Resultados para: [yellow]{busca}[/yellow]"

            # Constrói a tabela visual usando o rich
            tabela = Table(title=f"[bold cyan]{titulo}[/bold cyan]")
            tabela.add_column("Codigo", justify="center", style="cyan", no_wrap=True)
            tabela.add_column("Nome", style="magenta")
            tabela.add_column("Altura", style="yellow")

            total_cadastro = 0
            tem_registros = False

            # Itera sobre os resultados obtidos da base de dados
            for pessoa in cur:
                total_cadastro += 1
                tem_registros = True

                try:
                    nome_val = pessoa['nome']
                    altura_val = pessoa['altura']

                    # Valida individualmente campos nulos/vazios para evitar quebras visuais
                    nome_str = "[bold red]Nome Não informado[/]" if not nome_val else pessoa['nome']
                    altura_str = "[bold red]Altura Não informada[/]" if altura_val is None or altura_val == "" else str(
                        pessoa['altura'])

                    tabela.add_row(
                        str(pessoa["cod"]),
                        nome_str,
                        altura_str
                    )
                except Exception:
                    tabela.add_row(
                        str(pessoa["cod"]),
                        "[bold red]Erro no registo[/]",
                        "-"
                    )

            # Se não encontrou nenhum registo, avisa o utilizador
            if not tem_registros:
                print("[bold yellow]Nenhum cadastro foi encontrado.[/bold yellow]")
                return False
            else:
                # Imprime a tabela formatada e a contagem total de registos encontrados
                print(tabela)
                if not busca:
                    print(f"[green]Encontrados {total_cadastro} registos.[/green]\n")
                else:
                    print(f"[green]Encontrados {total_cadastro} para {busca}.[/green]\n")
                return True

    except Exception as erro:
        print(f"[bold red]Algo deu errado no: {erro}[/bold red]")
        return False


def buscar_pessoa(buscar) -> bool:
    """
    Função de atalho que converte o parâmetro de busca para string
    e reutiliza a engine robusta da função 'listar_pessoas'.
    """
    return listar_pessoas(str(buscar))


def banco_esta_vazio() -> bool:
    """
    Atua como um sentinela: verifica rapidamente se a tabela Pessoas
    possui pelo menos um registo guardado (retorna True se estiver vazia).
    """
    try:
        with sqlite3.connect(Nome_Banco) as db:
            cur = db.cursor()
            # Procura apenas o primeiro registo para poupar processamento
            cur.execute("SELECT 1 FROM Pessoas LIMIT 1")
            primeiro_registo = cur.fetchone()
            return primeiro_registo is None
    except Exception as erro:
        print(f"[bold red]Erro ao verificar a base de dados: {erro}[/bold red]")
        return False