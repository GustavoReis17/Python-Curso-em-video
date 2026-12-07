from abc import ABC, abstractmethod
from datetime import date

# Classe abstrata que serve de base para qualquer pessoa no sistema.
class Pessoa(ABC):
    def __init__(self, nome, nascimento):
        # Atributos protegidos, indicados pelo sublinhado único (_).
        self._nome = nome
        self._nascimento = nascimento

    # Getter e Setter para o Nome (Embora não estivesse explicitamente no diagrama,
    # é uma excelente prática de encapsulamento tê-los adicionado!)
    @property
    def nome(self):
        return self._nome

    @nome.setter
    def nome(self, valor_nome):
        self._nome = valor_nome

    # Getter e Setter para o Nascimento.
    @property
    def nascimento(self):
        return self._nascimento

    @nascimento.setter
    def nascimento(self, valor_ano):
        self._nascimento = valor_ano

    # Propriedade calculada dinamicamente.
    # O brilhantismo deste método é que a idade nunca fica desatualizada no banco de dados.
    # Ela é calculada na hora sempre que for solicitada, baseada no ano atual.
    @property
    def idade(self):
        ano_atual = date.today().year
        return ano_atual - self._nascimento