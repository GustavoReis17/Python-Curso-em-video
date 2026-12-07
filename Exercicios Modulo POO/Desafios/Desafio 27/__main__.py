"""
Desafio 027: Sistema de Batalha de RPG (Interacção entre Objectos)

Simule o sistema de batalha entre personagens de um RPG.
- Classe abstrata 'Personagem' com os métodos concretos 'atacar()' e 'receber_dano()'
  e o método abstrato 'curar()'.
- Classes filhas 'Guerreiro' e 'Mago' implementando as suas lógicas de cura e dano.
"""

from Mago import Mago
from Guerreiro import Guerreiro
import random
import time
from rich import print
from rich.rule import Rule


def main():
    # Instanciando os lutadores
    mago = Mago('Merlin')
    guerreiro = Guerreiro('Kratos')
    rodada = 1

    # O Rule desenha uma linha divisória estilizada no terminal
    print(Rule(title="[bold red]🥊 INÍCIO DO COMBATE 🥊[/bold red]"))

    # O combate (loop) continua enquanto ambos estiverem vivos
    while guerreiro.vida > 0 and mago.vida > 0:
        print(f"\n[bold white]--- Rodada {rodada} ---[/bold white]")
        time.sleep(1)

        # Lançamento de dados (D6) para decidir se tentam curar nesta rodada
        dadog = random.randint(1, 6)
        dadom = random.randint(1, 6)

        # ==========================================
        # TURNO DO GUERREIRO
        # ==========================================
        # O guerreiro ataca o mago (Passagem de objecto como parâmetro!)
        guerreiro.atacar(mago)
        time.sleep(1)

        # Verificação imediata de vitória
        if mago.vida <= 0:
            print(Rule(title=f"🏆 [bold yellow]O {guerreiro.nome} Venceu![/bold yellow] 🏆", style="green"))
            break

        # Inteligência Artificial básica: só cura se tirar mais de 4 no dado e precisar
        if dadog > 4 and guerreiro.vida < 30:
            guerreiro.curar()
            time.sleep(1)

        # ==========================================
        # TURNO DO MAGO
        # ==========================================
        mago.atacar(guerreiro)
        time.sleep(1)

        if guerreiro.vida <= 0:
            print(Rule(title=f"🏆 [bold yellow]O {mago.nome} Venceu![/bold yellow] 🏆", style="green"))
            break

        if dadom > 4 and mago.vida < 20:
            mago.curar()
            time.sleep(1)

        rodada += 1
        time.sleep(1.4)


if __name__ == '__main__':
    main()