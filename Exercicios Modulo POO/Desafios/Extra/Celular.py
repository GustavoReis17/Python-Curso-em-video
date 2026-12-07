import os  # Importa o módulo para interagir com o Sistema Operacional (ex: limpar terminal)
from rich import print  # Importa a função de print melhorada do Rich
from rich.panel import Panel  # Importa a classe para criar caixas decorativas
from pynput import keyboard  # Importa a biblioteca para monitorar o teclado

# --- CLASSE DO CELULAR (A LÓGICA DO OBJETO) ---
class Celular:
    def __init__(self):
        self.capacidade = 100  # Limite máximo da bateria
        self.bateria_atual = 40  # Carga inicial do celular
        self.ligado = True  # Estado inicial do aparelho

    def carregar(self, carregou):
        # Se colocar para carregar enquanto desligado, ele liga automaticamente
        if not self.ligado:
            self.ligado = True

        # Verifica se a nova carga ultrapassa o limite (trava em 100%)
        if self.bateria_atual + carregou >= self.capacidade:
            self.bateria_atual = self.capacidade
        else:
            self.bateria_atual += carregou

    def usar(self, gasto):
        # Verifica se o celular está ligado antes de permitir o uso
        if not self.ligado:
            return  # Se desligado, ignora qualquer comando

        # Verifica se o gasto vai zerar a bateria (trava em 0%)
        if self.bateria_atual - gasto <= 0:
            self.bateria_atual = 0
            self.ligado = False  # O celular desliga quando zera
        else:
            self.bateria_atual -= gasto

    def exibir_status(self):
        # Limpa o terminal para redesenhar o painel no mesmo lugar
        os.system('cls' if os.name == 'nt' else 'clear')

        # Lógica matemática para transformar 0-100% em 10 blocos visuais
        blocos_ativos = self.bateria_atual // 10
        blocos_vazios = 10 - blocos_ativos
        barra_bateria = "[teal]█[/]" * blocos_ativos
        fundo_bateria = "[grey37]█[/]" * blocos_vazios

        # Conteúdo que ficará dentro da caixa do painel
        conteudo = f"BATERIA = {barra_bateria}{fundo_bateria}"

        # Define uma mensagem dinâmica para o subtítulo baseada no estado
        if not self.ligado:
            status_msg = "[bold red]CELULAR DESLIGADO[/]"
        elif self.bateria_atual == 100:
            status_msg = "[bold green]100% CARREGADO[/]"
        else:
            status_msg = f"Nível: {self.bateria_atual}%"

        # Exibe o Painel formatado com os dados calculados
        print(Panel(
            conteudo,
            title="[bold blue]Celular[/]",
            subtitle=status_msg,
            expand=False,  # Mantém o tamanho justo ao conteúdo
            border_style="blue",
            padding=(1, 2)
        ))
        # Exibe as instruções fora do painel
        print("[grey50]  [>] Carregar | [<] Usar | [0] Sair[/]")


# --- CONFIGURAÇÃO INICIAL ---
c1 = Celular()  # Cria o objeto celular (instancia a classe)

# Função chamada sempre que uma tecla é pressionada
def ao_pressionar(tecla):
    try:
        # Verifica qual tecla foi apertada e chama o método correspondente
        if tecla.char == '>':
            c1.carregar(10)
        elif tecla.char == '<':
            c1.usar(10)
        elif tecla.char == '0':
            # Limpa a tela antes de sair para um fechamento limpo
            os.system('cls' if os.name == 'nt' else 'clear')
            print("[bold yellow]Até logo![/]")
            return False  # Encerra o ouvinte do teclado

        # Após qualquer comando, atualiza a tela
        c1.exibir_status()
    except AttributeError:
        # Ignora teclas especiais que não possuem .char
        pass


# --- INICIALIZAÇÃO DO PROGRAMA ---
c1.exibir_status()  # Exibe o estado inicial (40%)

# Inicia o ouvinte (Listener) e o mantém rodando até retornar False
with keyboard.Listener(on_press=ao_pressionar) as ouvinte:
    ouvinte.join()