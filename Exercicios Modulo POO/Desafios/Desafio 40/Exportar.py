from abc import ABC, abstractmethod

# Interface que define a obrigatoriedade do método exportar().
class Exportar(ABC):
    @abstractmethod
    def exportar(self, dados):
        pass

# ==========================================
# PADRÃO STRATEGY
# ==========================================
# Esta função recebe a 'estratégia' de exportação (XML ou JSON) e os dados.
# O sistema não precisa de saber como a exportação é feita, apenas pede o resultado.
def exportar_dados(formato, dados):
    print(formato.exportar(dados))