from abc import ABC, abstractmethod


# Crie classes para validadores de dados.
class Validador(ABC):

    # O uso de Type Hints (str, bool) ajuda as IDEs e outros programadores
    # a entenderem exatamente o que entra e o que sai da função.
    @abstractmethod
    def validar(self, valor: str) -> bool:
        pass


# ==========================================
# PADRÃO STRATEGY (INJEÇÃO DE DEPENDÊNCIA)
# ==========================================
# Esta função não precisa saber se está a validar um Email ou uma Senha.
# Ela apenas confia que o objeto passado possui o método 'validar()'.
def validar_dado(tipo_dado, valor: str) -> bool:
    return tipo_dado.validar(valor)