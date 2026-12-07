"""
Desafio 032: Sistema Bancário Interactivo (Encapsulamento e Menus)
"""

from Banco import Conta_Bancaria
import os
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt, FloatPrompt

console = Console()


# Função auxiliar para manter o terminal limpo e organizado
def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')


def menu_principal():
    conta_ativa = None

    while True:
        limpar_tela()

        # O Panel do Rich cria uma caixa estilizada no terminal
        texto_menu = (
            "[bold green][ 1 ][/bold green] 👤 Cadastrar nova conta\n"
            "[bold blue][ 2 ][/bold blue] 💵 Depositar\n"
            "[bold magenta][ 3 ][/bold magenta] 🏧 Sacar\n"
            "[bold cyan][ 4 ][/bold cyan] 📊 Status da Conta\n"
            "[bold red][ 0 ][/bold red] 🚪 Sair do programa"
        )
        painel = Panel(texto_menu, title="[bold cyan]🚀 SISTEMA BANCARIO[/bold cyan]", border_style="cyan", expand=False)
        console.print(painel)

        # O Prompt.ask faz a pergunta e VALIDA a entrada.
        # O programa não avança se o utilizador não digitar 1, 2, 3, 4 ou 0!
        opcao = Prompt.ask("\n[bold yellow]👉 Digite sua escolha[/bold yellow]", choices=["1", "2", "3", "4", "0"])

        # ==========================================
        # CONTROLADOR DE FLUXO
        # ==========================================
        if opcao == "1":
            novo_id = Prompt.ask("[cyan]Digite o ID da conta[/cyan]")
            novo_nome = Prompt.ask("[cyan]Digite o Nome do titular[/cyan]")
            # FloatPrompt garante que o utilizador vai digitar um número válido
            novo_saldo = FloatPrompt.ask("[cyan]Digite o saldo Inicial[/cyan]")

            # Instancia o objeto Conta_Bancaria
            conta_ativa = Conta_Bancaria(id_conta=novo_id, titular=novo_nome, saldo=novo_saldo)
            Prompt.ask("\n[dim]Pressione ENTER para voltar ao menu...[/dim]")

        elif opcao == "2":
            # Trava de segurança para impedir operações sem uma conta criada
            if conta_ativa:
                valor_deposito = FloatPrompt.ask("[cyan]Digite o valor a ser DEPOSITADO[/cyan]")
                conta_ativa.depositar(valor_deposito)
            else:
                console.print("[red]❌ Crie uma conta primeiro (Opção 1)![/red]")
            Prompt.ask("\n[dim]Pressione ENTER para voltar...[/dim]")

        elif opcao == "3":
            if conta_ativa:
                valor_saque = FloatPrompt.ask("[cyan]Digite o valor a ser SACADO[/cyan]")
                conta_ativa.sacar(valor_saque)
            else:
                console.print("[red]❌ Crie uma conta primeiro (Opção 1)![/red]")
            Prompt.ask("\n[dim]Pressione ENTER para voltar...[/dim]")

        elif opcao == "4":
            if conta_ativa:
                conta_ativa.status()
            else:
                console.print("[red]❌ Crie uma conta primeiro (Opção 1)![/red]")
            Prompt.ask("\n[dim]Pressione ENTER para voltar...[/dim]")

        elif opcao == "0":
            console.print("\n[bold red]Desligando o sistema... Até logo! 👋[/bold red]")
            break


if __name__ == "__main__":
    menu_principal()