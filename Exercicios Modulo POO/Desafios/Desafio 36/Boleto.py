from Pagamento import Pagamento
from rich import print

class Boleto(Pagamento):
    # Implementa a regra específica do Boleto
    def pagar(self):
        print(f'Pagamento [bold green]CONFIRMADO[/] de {self.fvalor} via [bold blue]Boleto[/]')