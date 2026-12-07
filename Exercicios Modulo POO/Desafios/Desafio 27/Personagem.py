from abc import ABC, abstractmethod
from rich import print


# Classe base abstrata para todos os personagens do jogo
class Personagem(ABC):
    def __init__(self, nome, vida):
        self.nome = nome
        self.vida = vida
        # Guardar a vida máxima é útil para garantir que a cura não ultrapasse este valor
        self.vida_maxima = vida

    # Método de Interacção: Um objecto a interagir directamente com outro
    def atacar(self, alvo):
        # A classe mãe não sabe como calcular o dano (isso é responsabilidade das filhas),
        # mas sabe o fluxo do ataque
        dano = self.calcular_dano()
        print(
            f"⚔️ [bold yellow]{self.nome}[/bold yellow] ataca [bold yellow]{alvo.nome}[/bold yellow] com [bold red]{dano} de dano![/bold red]")

        # Chama o método de receber dano no objecto inimigo
        alvo.receber_dano(dano)

    # Método para actualizar o próprio estado (Vida)
    def receber_dano(self, quantidade):
        self.vida -= quantidade
        # Impede que a vida fique negativa
        if self.vida < 0:
            self.vida = 0
        print(f"🩸 [bold yellow]{self.nome}[/bold yellow] agora tem [bold green]{self.vida} de PV[/bold green].")

    # Métodos Abstratos: Obrigam as classes filhas a definir as suas regras de dano e cura
    @abstractmethod
    def calcular_dano(self):
        pass

    @abstractmethod
    def curar(self):
        pass