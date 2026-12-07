from rich import print
from rich.table import Table


# Classe que representa um retângulo pelas suas medidas e área
class Retangulo:
    def __init__(self, base=None, altura=None):
        # Utiliza-se um sublinhado (_) para indicar que são atributos PROTEGIDOS.
        # É um aviso visual para outros programadores não mexerem aqui directamente.
        self._base = base
        self._altura = altura
        self._area = 0

    # ==========================================
    # GETTERS BÁSICOS
    # ==========================================
    @property
    def base(self):
        return self._base

    @property
    def altura(self):
        return self._altura

    @property
    def area(self):
        return self._area

    # ==========================================
    # SETTERS BÁSICOS
    # ==========================================
    @base.setter
    def base(self, base):
        self._base = base

    @altura.setter
    def altura(self, altura):
        self._altura = altura

    # ==========================================
    # PROPRIEDADES COMPOSTAS (TUPLOS)
    # ==========================================
    @property
    def medidas(self):
        # Retorna a base e a altura embaladas num Tuplo
        return self._base, self._altura

    @medidas.setter
    def medidas(self, novos_base_altura):
        # 1. Desempacotamento de Tuplo (Tuple Unpacking):
        # O Python sabe que 'novos_base_altura' contém dois valores.
        # Ele distribui o primeiro para 'nova_base' e o segundo para 'nova_altura'.
        nova_base, nova_altura = novos_base_altura

        # 2. Actualiza os atributos protegidos
        self._base = nova_base
        self._altura = nova_altura

        # 3. Calcula a área automaticamente sempre que as medidas são alteradas
        self._area = nova_altura * nova_base

        # 4. Feedback visual com o Rich Table
        tabela = Table(title='Retângulo')
        tabela.add_column('Base', justify='center', style='cyan')
        tabela.add_column('Altura', justify='center', style='cyan')
        tabela.add_column('Área', justify='center', style='blue')

        tabela.add_row(f"{self._base} cm", f"{self._altura} cm", f"{self._area} cm²")
        print(tabela)