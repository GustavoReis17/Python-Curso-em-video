from abc import ABC, abstractmethod


class Bebidaquente(ABC):

    # ==========================================
    # O TEMPLATE METHOD (Esqueleto do Algoritmo)
    # ==========================================
    # Este método orquestra a ordem exata em que as coisas devem acontecer.
    # Toda bebida quente ferve a água, depois mistura, depois serve.
    def preparar(self):
        frase = "Preparando sua bebida"
        # Centraliza a string em 60 caracteres preenchendo os espaços vazios com '-'
        print(f"{frase:-^60}")

        self.ferver_agua()  # Passo 1: Fixo para todos
        self.misturar()  # Passo 2: Cada filha faz do seu jeito
        self.servir()  # Passo 3: Cada filha faz do seu jeito

        frase2 = "Bebida já pronta"
        print(f"{frase2:-^60}\n")

    # Método Concreto: Implementação padrão para todas as bebidas.
    # Afinal, ferver água é igual para chá, café ou leite.
    def ferver_agua(self):
        print('1. Fervendo a agua em 100 graus Celsius')

    # Métodos Abstratos: A classe pai não sabe como misturar ou servir,
    # então ela OBRIGA as classes filhas a criarem essas regras.
    @abstractmethod
    def misturar(self):
        pass

    @abstractmethod
    def servir(self):
        pass