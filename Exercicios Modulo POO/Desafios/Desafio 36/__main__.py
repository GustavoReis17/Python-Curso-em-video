"""
Desafio 036: Simulador de Pagamentos (Polimorfismo e Injeção de Dependência)

- Classe abstrata 'Pagamento' com atributo protegido '_valor',
  propriedade '@fvalor' e método abstrato 'pagar()'.
- Classes filhas 'Boleto', 'PIX' e 'Crédito'.
"""

from Pix import Pix
from Boleto import Boleto
from Credito import Credito
from Pagamento import finalizar_compra


def main():
    # Instanciamos o objeto da forma de pagamento diretamente dentro da função.
    # O Polimorfismo garante que o método 'pagar()' correto seja executado em cada caso.

    # 1. Pagamento via Pix (10.000,00)
    finalizar_compra(Pix(), 10000)

    # 2. Pagamento via Boleto (15.000,00)
    finalizar_compra(Boleto(), 15000)

    # 3. Pagamento via Crédito (20.000,00)
    finalizar_compra(Credito(), 20000)


if __name__ == '__main__':
    main()