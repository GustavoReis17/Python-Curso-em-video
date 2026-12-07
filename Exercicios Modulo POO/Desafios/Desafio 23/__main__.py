"""
Desafio 023: Herança e Classes Abstratas

Implemente o seguinte diagrama de classes[cite: 5]:
- Classe abstrata 'Poligono' com atributo 'qtd_lados' e métodos abstratos 'perimetro()' e 'area()'[cite: 5].
- Classe 'Quadrado' herdando de 'Poligono'[cite: 5].
- Classe 'Circulo' herdando de 'Poligono'[cite: 5].
"""

from Quadrado import Quadrado
from Circulo import Circulo
from rich import print
from rich.table import Table


def main():
    # ==========================================
    # A MÁGICA DO POLIMORFISMO
    # ==========================================
    # Colocamos objetos totalmente diferentes (Circulo e Quadrado) na mesma lista.
    # Podemos fazer isso porque, no fundo, AMBOS SÃO "Poligonos".
    formas = [
        Circulo(raio=5),
        Quadrado(lado=5)
    ]

    # Criando uma única tabela genérica para exibir o relatório
    tabela = Table(title="Relatório de Geometria")
    tabela.add_column("Forma", style="cyan")
    tabela.add_column("Perímetro", justify="center", style="green")
    tabela.add_column("Área", justify="center", style="yellow")

    for forma in formas:
        # type(forma).__name__ é um truque excelente do Python para pegar
        # o nome da classe do objeto em formato de String.
        nome = type(forma).__name__

        # Aqui o Polimorfismo brilha: o loop NÃO SABE se 'forma' é quadrado ou círculo.
        # Ele só confia no contrato da classe abstrata: "Se é um Poligono, com certeza
        # tem .perimetro() e .area()". E o Python se vira para chamar a fórmula certa!
        tabela.add_row(
            nome,
            f"{forma.perimetro():.1f}",
            f"{forma.area():.1f}"
        )

    print(tabela)


if __name__ == '__main__':
    main()