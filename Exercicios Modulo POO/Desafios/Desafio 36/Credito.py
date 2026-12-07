from Pagamento import Pagamento
from rich import print

class Credito(Pagamento):
    # Implementa a regra específica do Cartão de Crédito
    def pagar(self):
        print(f'Pagamento [bold green]CONFIRMADO[/] de {self.fvalor} via [bold blue]Credito[/]')