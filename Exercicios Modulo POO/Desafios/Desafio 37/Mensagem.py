from rich import print
from rich.panel import Panel
from rich.console import Console

console = Console()


# Classe base que implementa um sistema de mensagens padronizadas.
class Mensagem:
    def __init__(self, msg):
        # Passa pelo setter para garantir que é convertida para string
        self.mensagem = msg

        # Valores por defeito definidos para agir como a mensagem padrão (Aviso)
        self._tipo = 'Aviso'
        self._icone = ':speech_balloon:'
        self.cor_tema = "white"

    # ==========================================
    # ENCAPSULAMENTO DOS ATRIBUTOS PROTEGIDOS
    # ==========================================
    @property
    def mensagem(self):
        return self._mensagem

    @mensagem.setter
    def mensagem(self, msg):
        try:
            # Validação simples para garantir que a mensagem é texto
            msg_convertida = str(msg)
            self._mensagem = msg_convertida
        except ValueError:
            print("Erro: Por favor, informe uma mensagem válida!!")

    @property
    def tipo(self):
        return self._tipo

    @tipo.setter
    def tipo(self, tipo):
        self._tipo = tipo

    @property
    def icone(self):
        return self._icone

    @icone.setter
    def icone(self, icone):
        self._icone = icone

    # ==========================================
    # MÉTODO DE RENDERIZAÇÃO
    # ==========================================
    def mostrar(self):
        # Utiliza os atributos da própria classe para montar um painel dinâmico do Rich.
        mostrar = Panel(
            f'{self.mensagem}',
            title=' {} {} {} '.format(self._icone, self._tipo, self._icone),
            border_style=self.cor_tema
        )
        console.print(mostrar)