from rich import print
from Pagamento import Pagamento

class Pix(Pagamento):
    # Implementa a regra específica do PIX
    def pagar(self):
        print(f'Pagamento [bold green]CONFIRMADO[/] de {self.fvalor} via [bold blue]Pix[/]')