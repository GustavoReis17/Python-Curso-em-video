"""
Desafio 022: Simulador de Controle Remoto

Crie a classe ControleRemoto, onde vamos simular o funcionamento de um controle simples (canal, volume e liga / desliga)[cite: 4].
"""

# Biblioteca padrão do Python para interagir com o Sistema Operacional (usada para limpar a tela).
import os
# O 'Panel' do rich cria caixas (painéis) bonitas ao redor do nosso texto.
from rich import print
from rich.panel import Panel
# Pynput é uma biblioteca externa fantástica para capturar teclas em tempo real,
# sem precisar que o usuário aperte "Enter" (como no input() normal).
from pynput import keyboard


class ControleRemoto:
    def __init__(self):
        # Estado inicial da nossa TV
        self.ligado = False
        self.volume = 1
        self.canal = 1

    def botao_power(self):
        # O operador 'not' inverte o estado booleano (Se é True vira False, e vice-versa).
        self.ligado = not self.ligado

    def mais_volume(self):
        # Só aumenta se a TV estiver ligada e o volume não tiver atingido o máximo (5).
        if self.ligado and self.volume < 5:
            self.volume += 1

    def menos_volume(self):
        # Só diminui se a TV estiver ligada e o volume não tiver atingido o mínimo (1).
        if self.ligado and self.volume > 1:
            self.volume -= 1

    def mais_canal(self):
        if self.ligado:
            # Lógica circular (Loop): Se o canal for maior ou igual a 5, volta pro 1.
            # Senão, apenas avança para o próximo.
            self.canal = 1 if self.canal >= 5 else self.canal + 1

    def menos_canal(self):
        if self.ligado:
            # Lógica circular reversa: Se o canal for 1, o botão de voltar vai para o 5.
            self.canal = 5 if self.canal <= 1 else self.canal - 1

    def exibir_status(self):
        # Limpa o terminal para dar a sensação de que a tela da TV está atualizando no mesmo lugar.
        # 'cls' é para Windows (nt) e 'clear' para Linux/Mac.
        os.system('cls' if os.name == 'nt' else 'clear')

        if self.ligado:
            # Lógica para desenhar os Canais na tela
            canais_gui = ""
            for i in range(1, 6):
                if i == self.canal:
                    # Destaca o canal atual em amarelo
                    canais_gui += f"[on yellow] {i} [/] "
                else:
                    # Deixa os outros canais cinza
                    canais_gui += f"[grey37] {i} [/] "

            # Lógica visual da barra de Volume (Multiplicação de Strings)
            # Obs: Corrigi um pequeno erro de sintaxe que havia no seu código original aqui!
            barra_vol = "[teal]█[/]" * self.volume
            fundo_vol = "[grey37]█[/]" * (5 - self.volume)

            # Monta o texto que vai dentro do Painel
            conteudo = f"CANAL  =  {canais_gui}\nVOLUME =  {barra_vol}{fundo_vol}"
            estilo = "green"
            titulo = "[bold green][ TV LIGADA ][/]"
        else:
            # Tela preta/desligada
            conteudo = "\n[bold red]SISTEMA DESLIGADO[/]\n"
            estilo = "red"
            titulo = "[bold red][ TV ][/]"

        # 1. Desenha o Painel da TV usando a biblioteca rich
        print(Panel(
            conteudo,
            title=titulo,
            expand=False,
            border_style=estilo
            # Obs: Removi o "@++0" que estava gerando erro de sintaxe aqui.
        ))

        # 2. Instruções do lado de fora (No "rodapé" do terminal)
        print("[grey50]  [@] Power | [+][-] Vol | [>][<] Canal | [0] Sair[/]")


# ==========================================
# CONFIGURAÇÃO E EVENTOS DE TECLADO (PYNPUT)
# ==========================================
minha_tv = ControleRemoto()


# Função de CallBack: É chamada automaticamente toda vez que uma tecla é pressionada
def ao_pressionar(tecla):
    try:
        # Verifica qual tecla foi pressionada e chama o método correspondente da TV
        if tecla.char == '@':
            minha_tv.botao_power()
        elif tecla.char == '+':
            minha_tv.mais_volume()
        elif tecla.char == '-':
            minha_tv.menos_volume()
        elif tecla.char == '>':
            minha_tv.mais_canal()
        elif tecla.char == '<':
            minha_tv.menos_canal()
        elif tecla.char == '0':
            # Tecla de saída do programa
            os.system('cls' if os.name == 'nt' else 'clear')
            print("[bold yellow]TV desconectada da tomada. Até logo![/]")
            return False  # Retornar False encerra o Listener do pynput

        # Atualiza a tela da TV após a ação da tecla
        minha_tv.exibir_status()

    except AttributeError:
        # Ignora teclas especiais (como Shift, Ctrl, Alt) que não têm o atributo .char
        pass


# --- INICIALIZAÇÃO DO PROGRAMA ---
# Mostra a tela desligada pela primeira vez
minha_tv.exibir_status()

# Inicia o "Ouvinte" (Listener) do teclado. Ele vai ficar rodando em segundo plano
# capturando as teclas e chamando a função 'ao_pressionar'.
with keyboard.Listener(on_press=ao_pressionar) as ouvinte:
    ouvinte.join()