from abc import ABC, abstractmethod

# Classe abstrata que serve de molde para qualquer tipo de ficheiro.
class Arquivo(ABC):
    def __init__(self, nome, tamanho_em_bytes):
        self.nome = nome
        # O atributo é protegido (_) para que as classes filhas o possam definir diretamente.
        self._extensao = ""
        # Regra de negócio inserida no construtor: converte bytes para Megabytes
        self.tamanho = tamanho_em_bytes / 1000000

    # Getter e Setter para a extensão protegida.
    @property
    def extensao(self):
        return self._extensao

    @extensao.setter
    def extensao(self, ext):
        self._extensao = ext

    # ==========================================
    # PROPRIEDADE FORMATADA (Leitura)
    # ==========================================
    # O decorador @property permite aceder a este método como se fosse uma variável.
    # Ele junta o nome, a extensão e o tamanho formatado numa única string legível.
    @property
    def nome_completo(self):
        return f"'{self.nome}{self._extensao}'({self.tamanho:.1f} MB)"

    # Método abstrato que obriga as filhas a ensinarem como o ficheiro deve ser aberto.
    @abstractmethod
    def abrir_arquivo(self):
         pass