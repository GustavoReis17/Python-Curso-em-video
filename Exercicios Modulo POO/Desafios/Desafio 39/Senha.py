from Validador import Validador
from rich import print

class Senha(Validador):
    def validar(self, valor: str) -> bool:
        # Regra de Segurança: Mínimo de 8 caracteres
        if len(valor) < 8:
            print("Erro: A senha precisa ter pelo menos 8 caracteres.")
            return False

        # Regra de Segurança: Pelo menos uma letra maiúscula
        # O 'any()' é uma função fantástica em Python para verificar se
        # pelo menos um item num iterável é Verdadeiro.
        if not any(letra.isupper() for letra in valor):
            print("Erro: A senha precisa ter pelo menos uma letra maiúscula.")
            return False

        # Regra de Segurança: Pelo menos um caractere especial (não alfanumérico)
        if not any(not letra.isalnum() for letra in valor):
            print("Erro: A senha precisa ter pelo menos um Caractere especial.")
            return False

        print(f"Sucesso: Senha válida!")
        return True