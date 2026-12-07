from Moto import *
from Caminhao import *
from Drone import *
from rich.table import Table
from rich import print


def main():
    dist = 70

    # A MÁGICA DO POLIMORFISMO:
    # Uma única lista contendo objetos totalmente diferentes, mas que
    # respeitam o mesmo contrato (Transporte).
    viagens = [Moto(dist), Caminhao(dist), Drone(dist)]

    tabela = Table(title="Tabela de fretes")
    tabela.add_column("Distância", style="cyan")
    tabela.add_column("Tipo", justify="center", style="green")
    tabela.add_column("Frete", justify="center", style="yellow")

    for viagem in viagens:
        nome = type(viagem).__name__

        # O for loop não se importa com qual veículo é qual.
        # Ele só confia que todos têm o método calc_frete() e puxa o resultado.
        valor = viagem.calc_frete()

        tabela.add_row(
            f"{viagem.dist}KM",
            nome,
            str(valor).replace(".", ",")
        )

    print(tabela)


if __name__ == '__main__':
    main()