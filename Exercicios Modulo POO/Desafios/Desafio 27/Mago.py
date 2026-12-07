from Personagem import Personagem
import random
from rich import print


class Mago(Personagem):
    def __init__(self, nome):
        # O Mago tem menos vida base (20)
        super().__init__(nome, vida=20)
        self.uso_cura = 2

    # Regra de dano específica: 2 dados de 6 faces (potencial maior, mas mais instável)
    def calcular_dano(self):
        return random.randint(1, 6) + random.randint(1, 6)

    # Regra de cura específica do Mago
    def curar(self):
        if self.uso_cura > 0 and self.vida < 20 and self.vida > 0:
            valor = random.randint(1, 6) + random.randint(1, 6)
            self.vida += valor
            if self.vida > 20:
                self.vida = 20

            self.uso_cura -= 1
            print(f"✨ [bold blue]{self.nome} usou magia e curou {valor} PV![/bold blue] (Restam {self.uso_cura} usos)")

        elif self.uso_cura <= 0:
            # Corrigido: self.nome_magia não existia. Substituído por self.nome.
            print(f"❌ [bold cyan]O Mago {self.nome} está sem mana para curar![/bold cyan]")