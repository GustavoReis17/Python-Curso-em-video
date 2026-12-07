from abc import ABC, abstractmethod
from rich import print

# Cria um simulador que gerencie pagamentos em diferentes tipos.
class Pagamento(ABC):
    def __init__(self):
        # Atributo protegido (# valor) conforme exigido no diagrama.
        self._valor_pagamento = 0

    @property
    def valor_pagamento(self):
        return self._valor_pagamento

    # Validação de segurança: garante que o valor recebido pode ser convertido para número.
    @valor_pagamento.setter
    def valor_pagamento(self, valor):
        try:
            valor_convertido = float(valor)
            self._valor_pagamento = valor_convertido
        except ValueError:
            print("Erro: Por favor, informe um valor numérico válido!")

    # Propriedade formatada (@fvalor) exigida no diagrama.
    @property
    def fvalor(self):
        # Truque clássico de formatação:
        # 1. Formata com separador de milhares americano (ex: 10,000.00)
        # 2. Troca a vírgula por um '_' temporário (10_000.00)
        # 3. Troca o ponto por vírgula (10_000,00)
        # 4. Troca o '_' por ponto (10.000,00)
        return f"R$ {self._valor_pagamento:,.2f}".replace(",", "_").replace(".", ",").replace("_", ".")

    # Método abstrato que todas as filhas (Boleto, PIX, Crédito) têm de implementar.
    @abstractmethod
    def pagar(self):
        pass

# ==========================================
# INJECÇÃO DE DEPENDÊNCIA (DESIGN PATTERN)
# ==========================================
# Esta função externa é o verdadeiro "motor" do sistema.
# Ela não quer saber se 'metodo_pagamento' é Pix, Boleto ou Crédito.
# Desde que herde de 'Pagamento', a função sabe que pode chamar .valor_pagamento e .pagar()!
def finalizar_compra(metodo_pagamento, valor_compra):
    metodo_pagamento.valor_pagamento = valor_compra
    metodo_pagamento.pagar()