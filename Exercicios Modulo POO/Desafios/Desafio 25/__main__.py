"""
Desafio 025: Cálculo de Fretes com Polimorfismo

Crie classes capazes de calcular fretes de veículos diferentes[cite: 17].
"""
from Moto import *
from Caminhao import *
from Drone import *
from rich import print

def main():
    # Definindo as distâncias
    dist1 = 25
    dist2 = 8
    dist3 = 76

    # Instanciando os objetos
    entrega = Moto(dist1)
    entrega2 = Drone(dist2)
    entrega3 = Caminhao(dist3)

    # type(objeto).__name__ extrai o nome da classe dinamicamente
    print(f'O Frete de {type(entrega).__name__} em {dist1} Km = [bold blue]{entrega.calc_frete()}[/] reais'.replace(".", ","))
    print(f'O Frete de {type(entrega2).__name__} em {dist2} Km = [bold blue]{entrega2.calc_frete()}[/] reais'.replace(".", ","))
    print(f'O Frete de {type(entrega3).__name__} em {dist3} Km = [bold blue]{entrega3.calc_frete()}[/] reais'.replace(".", ","))

if __name__ == '__main__':
    main()