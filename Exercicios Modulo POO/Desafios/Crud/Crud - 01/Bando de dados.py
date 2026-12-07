import sqlite3
from datetime import datetime
from rich import print
from rich.rule import Rule
from rich.table import Table

# Desenha uma linha divisória estilizada no terminal com um título em ciano
print(Rule("[bold cyan]Consulta de Amigos[/bold cyan]", style="cyan"))

# Recolhe o nome ou termo que o utilizador quer procurar, removendo espaços extras nas pontas
busca = input("\nQuem você está procurando? ").strip()

# Desenha outra linha divisória para separar visualmente a entrada de dados
print(Rule(style="cyan"))

# Obtém a data atual do sistema para o cálculo exato da idade mais tarde
data_atual = datetime.today().date()

try:
    # Estabelece a conexão com a base de dados 'Amigos.db' de forma segura (fecha automaticamente)
    with sqlite3.connect("Amigos.db") as banco:
        # Define o row_factory para permitir aceder às colunas pelo nome (ex: amigo['Nome'])
        banco.row_factory = sqlite3.Row
        cur = banco.cursor()

        # Executa a query SQL procurando amigos cujo nome contenha o termo digitado (case-insensitive parcial)
        cur.execute(
            "SELECT * FROM Amigos WHERE nome LIKE ?", (f"%{busca}%",)
        )

        # Inicializa a tabela estilizada da biblioteca 'rich' para os resultados
        tabela = Table(title=f"Resultados para: [yellow]{busca}[/yellow]")
        tabela.add_column("ID", justify="center", style="cyan", no_wrap=True)
        tabela.add_column("Nome", style="magenta")
        tabela.add_column("Nascimento", justify="center", style="green")
        tabela.add_column("Idade", justify="center", style="yellow")

        total_cadastro = 0
        tem_registros = False

        # Percorre cada registo retornado pela consulta ao banco de dados
        for amigo in cur:
            total_cadastro += 1
            tem_registros = True
            try:
                # Valida se a data de nascimento está vazia ou nula (None) no banco
                if amigo["Nascimento"] == "" or amigo["Nascimento"] is None:
                    tabela.add_row(
                        str(amigo["Id"]),
                        amigo["Nome"],
                        "[bold red]Não informada[/]",
                        "-",
                    )
                else:
                    # Converte a string do banco (YYYY-MM-DD) para o formato brasileiro (DD/MM/YYYY)
                    data_Nascimento = datetime.strptime(
                        amigo["Nascimento"], "%Y-%m-%d"
                    ).strftime("%d/%m/%Y")

                    # Converte para objeto data para o cálculo preciso da idade
                    data_idade = datetime.strptime(
                        amigo["Nascimento"], "%Y-%m-%d"
                    ).date()

                    # Calcula a idade exata subtraindo os anos e comparando mês/dia atual com o de nascimento
                    idade = (
                        data_atual.year
                        - data_idade.year
                        - (
                            (data_atual.month, data_atual.day)
                            < (data_idade.month, data_idade.day)
                        )
                    )

                    # Adiciona a linha formatada com sucesso à tabela
                    tabela.add_row(
                        str(amigo["Id"]),
                        amigo["Nome"],
                        data_Nascimento,
                        f"{idade} anos",
                    )
            except Exception:
                # Tratamento de erro individual caso a data esteja corrompida ou inválida
                tabela.add_row(
                    str(amigo["Id"]),
                    amigo["Nome"],
                    "[bold red]Data Inválida[/bold red]",
                    "-",
                )

        # Verifica se nenhum registo foi encontrado na busca
        if not tem_registros:
            print("[bold yellow]Nenhum cadastro foi encontrado.[/bold yellow]")
        else:
            # Mostra a tabela bonita no terminal e o total de registos encontrados
            print(tabela)
            print(
                f"[green]Encontrados {total_cadastro} cadastros com '{busca}'.[/green]"
            )

except Exception as erro:
    # Tratamento global caso ocorra algum erro na conexão ou execução do SQLite
    print(f"[bold red]Algo deu errado no: {erro}[/bold red]")