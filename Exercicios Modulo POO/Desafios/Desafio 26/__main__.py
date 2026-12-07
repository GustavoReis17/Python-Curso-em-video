"""
Desafio 026: Cálculo de Salários com Herança e Polimorfismo

Crie a estrutura capaz de calcular salários de Funcionários diferentes.
- Classe abstrata 'Funcionario' com o método abstrato 'calc_sal()' e o método concreto 'analisar_sal()'.
- Classes filhas 'Horista' e 'Mensalista' que ensinam como calcular o seu próprio salário bruto.
"""

from Horista import Horista
from Mensalista import Mensalista
from rich import print
from rich.table import Table


def main():
    # Instanciando os funcionários
    h1 = Horista('Gustavo', 50, 50)
    m1 = Mensalista('Magno', 9500)

    # Polimorfismo: Tratando objetos diferentes da mesma forma
    func = [h1, m1]

    # Preparando a parte visual com a biblioteca Rich
    tabela = Table(title="Relatório de Funcionários")
    tabela.add_column("Nome", justify="center")
    tabela.add_column("Tipo", justify="center")
    tabela.add_column("Salário Bruto", justify="center", style="green")
    tabela.add_column("Salário Líquido", justify="center", style="cyan")
    tabela.add_column("QTD Sal. Mín", justify="center", style="cyan")

    for funcs in func:
        # 1. Mandamos o funcionário fazer as próprias contas (método das filhas)
        funcs.calcula_salario()

        # 2. Mandamos analisar os impostos (método da mãe, igual para todos)
        funcs.analisar_salario()

        # 3. Pegamos o nome da classe (Horista, Mensalista)
        tipo = type(funcs).__name__

        # 4. Injetamos os atributos atualizados na tabela
        tabela.add_row(
            funcs.nome,
            tipo,
            f"R$ {funcs.sal_bruto:.2f}".replace(".", ","),
            f"R$ {funcs.salario:.2f}".replace(".", ","),
            f"{funcs.qtd_sal_minimo:.1f} SM"
        )

    print(tabela)


if __name__ == '__main__':
    main()