from Mensagem import Mensagem

# Representa a notificação de Erro.
class Erro(Mensagem):
    def __init__(self, msg):
        super().__init__(msg)
        # Substitui os valores padrão da classe mãe pelas características de um Erro
        self.tipo = 'Erro'
        self.icone = ':x:'
        self.cor_tema = "red"