from Arquivo import Arquivo
from rich import print

class DOC(Arquivo):
    def __init__(self, nome, tamanho):
        # Repassa o nome e o tamanho para a classe mãe tratar.
        super().__init__(nome, tamanho)
        # Define a extensão específica deste tipo de ficheiro.
        self._extensao = ".docx"

    # Implementação polimórfica do método de abertura.
    def abrir_arquivo(self):
        print(f'Abrindo o Documento {self.nome_completo} no Word')