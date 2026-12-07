from Personagem import Personagem
import random
from rich import print


class Guerreiro(Personagem):
    def __init__(self, nome):
        # O Guerreiro começa com 30 de vida por defeito
        super().__init__(nome, vida=30)
        # Recurso limitado de curas
        self.uso_cura = 3

    # Regra de dano específica: 1 dado de 6 faces + 3 de bónus fixo
    def calcular_dano(self):
        return random.randint(1, 6) + 3

    # Regra de cura específica do Guerreiro
    def curar(self):
        if self.uso_cura > 0 and self.vida < 30 and self.vida > 0:
            valor = random.randint(1, 6) + 2
            self.vida += valor
            # Trava para não ultrapassar a vida máxima
            if self.vida > 30:
                self.vida = 30

            self.uso_cura -= 1
            print(f"🛡️ [bold green]{self.nome} se curou em {valor} PV![/bold green] (Restam {self.uso_cura} usos)")

        elif self.uso_cura <= 0:
            print(f"❌ [bold cyan]Guerreiro {self.nome} está sem fôlego para curar![/bold cyan]")