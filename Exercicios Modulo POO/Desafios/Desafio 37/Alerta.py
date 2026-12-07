from Mensagem import Mensagem

# Representa o "Aviso" especializado do diagrama original.
class Alerta(Mensagem):
    def __init__(self, msg):
        super().__init__(msg)
        # Substitui os valores padrão da classe mãe pelas características de um Alerta
        self.tipo = 'Alerta'
        self.icone = ':warning:'
        self.cor_tema = "yellow"