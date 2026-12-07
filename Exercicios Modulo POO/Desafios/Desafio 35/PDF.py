from Arquivo import Arquivo
from rich import print

class PDF(Arquivo):
    def __init__(self, nome, tamanho):
        super().__init__(nome, tamanho)
        self._extensao = ".pdf"[cite: 64]

    def abrir_arquivo(self):
        print(f'Abrindo o Documento {self.nome_completo} no Adobe Reader')