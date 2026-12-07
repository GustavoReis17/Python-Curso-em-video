from Cadastros import (
    criar_banco,
    cadastrar_pessoa,
    listar_pessoas,
    atualizar_pessoa,
    excluir_pessoa,
    buscar_pessoa,
    banco_esta_vazio
)
from time import sleep
from rich import print
from rich.panel import Panel
from rich.console import Console

# Instancia o console do rich para gerir inputs estilizados de forma segura
console = Console()


def exibir_menu():
    """
    Constrói e exibe visualmente o menu principal do sistema
    utilizando formatação de cores e um painel (Panel) do rich.
    """
    opcoes = (
        "[bold cyan]1[/bold cyan] - [bold]Cadastrar Usuário[/]\n"
        "[bold cyan]2[/bold cyan] - [bold]Listar Usuários[/]\n"
        "[bold cyan]3[/bold cyan] - [bold]Atualizar Usuário[/]\n"
        "[bold cyan]4[/bold cyan] - [bold]Excluir Usuário[/]\n"
        "[bold cyan]5[/bold cyan] - [bold]Buscar por Nome[/]\n"
        "[bold red]0[/bold red] - [bold]Sair[/]"
    )

    # Cria uma caixa/painel centrada à volta das opções do menu
    painel = Panel(
        opcoes,
        title="[bold yellow]Sistema de Cadastros[/bold yellow]",
        expand=False,  # Ajusta a largura do painel estritamente ao tamanho do texto
        border_style="cyan"  # Cor da borda exterior
    )

    print()  # Espaçamento superior estético
    print(painel)


def main():
    """
    Função principal que controla o fluxo de execução da aplicação,
    o ciclo do menu (while True) e o direcionamento de rotas (match/case).
    """
    # Garante que a base de dados e a tabela existem antes de arrancar o sistema
    if not criar_banco():
        print('[red]Algum problema encontrado na criação do banco![/]')
        raise SystemExit  # Encerra o programa imediatamente se houver falha crítica no banco

    # Loop infinito que mantém o menu ativo até o utilizador decidir sair (opção 0)
    while True:
        exibir_menu()

        # Recolhe a opção escolhida pelo utilizador e remove espaços indesejados nas pontas
        opcao = console.input("[bold cyan]Escolha uma das opções acima: [/bold cyan]").strip()

        # Estrutura moderna de seleção de rotas (substitui os antigos if/elif)
        match opcao:
            case "1":
                # --- OPÇÃO 1: CADASTRAR ---
                print("\n[bold cyan]--- Cadastro de Nova Pessoa ---[/bold cyan]")
                nome_input = console.input("Digite o nome da pessoa: ")
                altura_input = console.input("Digite a altura (ex: 1.86): ")

                # Envia os dados recolhidos para a função de cadastro do módulo Cadastros
                cadastrar_pessoa(nome_input, altura_input)

            case "2":
                # --- OPÇÃO 2: LISTAR ---
                # Verifica primeiro se o banco está vazio para evitar exibir tabelas vazias
                if banco_esta_vazio():
                    print("[bold yellow]Aviso: Ainda não existem pessoas cadastradas na base de dados![/bold yellow]")
                else:
                    listar_pessoas()

            case "3":
                # --- OPÇÃO 3: ATUALIZAR ---
                if banco_esta_vazio():
                    print("[bold yellow]Aviso: Ainda não existem pessoas cadastradas para atualizar![/bold yellow]")
                else:
                    # Lista primeiro para o utilizador consultar os códigos (ID) disponíveis
                    listar_pessoas()
                    print()
                    try:
                        # Pede o código e converte estritamente para inteiro, prevenindo erros de tipo
                        codigo = int(
                            console.input("[bold cyan]Digite o código do usuário que deseja atualizar: [/bold cyan]"))
                        atualizar_pessoa(codigo)
                    except ValueError:
                        print("[bold red]Erro! O código deve ser um número inteiro.[/bold red]")

            case "4":
                # --- OPÇÃO 4: EXCLUIR ---
                if banco_esta_vazio():
                    print("[bold yellow]Aviso: Ainda não existem pessoas cadastradas para excluir![/bold yellow]")
                else:
                    listar_pessoas()
                    print()
                    try:
                        # Pede o código da pessoa a ser removida
                        codigo = int(
                            console.input("[bold cyan]Digite o código do usuário que deseja excluir: [/bold cyan]"))

                        # Pergunta de confirmação de segurança antes de apagar permanentemente
                        print(f'[yellow]Você tem certeza que deseja excluir o registo {codigo}? (S/N)[/yellow] ',
                              end='')
                        certeza = console.input().strip().lower()

                        if certeza == 's':
                            excluir_pessoa(codigo)
                        else:
                            print('[cyan]Operação cancelada.[/cyan]')
                    except ValueError:
                        print("[bold red]Erro! O código deve ser um número inteiro.[/bold red]")

            case "5":
                # --- OPÇÃO 5: BUSCAR POR NOME ---
                if banco_esta_vazio():
                    print("[bold yellow]Aviso: Ainda não existem pessoas cadastradas para buscar![/bold yellow]")
                else:
                    nome_busca = console.input("[bold cyan]Digite o nome da pessoa que deseja buscar: [/bold cyan]")
                    buscar_pessoa(nome_busca)

            case "0":
                # --- OPÇÃO 0: SAIR ---
                print('[bold cyan]Encerrando o sistema... Até logo![/bold cyan]')
                sleep(0.5)  # Pequena pausa dramática antes de fechar
                break  # Sai do ciclo while True e encerra a aplicação

            case _:
                # --- CASO PADRÃO (ERRO DE DIGITAÇÃO) ---
                print('\n[bold red]Erro![/bold red] [bold]Opção inválida! Escolha entre 0 e 5.[/bold]\n')

        # Pausa o ecrã para o utilizador conseguir ler os resultados antes de redesenhar o menu
        console.input("\n[dim]Pressione Enter para continuar...[/dim]")


# Ponto de entrada padrão do script em Python
if __name__ == '__main__':
    main()