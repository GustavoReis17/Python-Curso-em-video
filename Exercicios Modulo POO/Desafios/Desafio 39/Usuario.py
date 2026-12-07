from Validador import Validador
from rich import print

class Usuario(Validador):
    def validar(self, valor: str) -> bool:
        # Regra 1: De 5 a 20 caracteres.
        if len(valor) < 5 or len(valor) > 20:
            print("Erro: Tamanho inválido. O usuário deve ter entre 5 e 20 caracteres.")
            return False

        # Regra 2, 3 e 4: Letras minúsculas, números e símbolo de sublinhado.
        for caractere in valor:
            # Correção: islower() garante que só entram minúsculas, em vez de isalpha().
            if not caractere.islower() and not caractere.isdigit() and caractere != '_':
                print(f"Erro: Caractere inválido encontrado ('{caractere}'). Use apenas minúsculas, números ou '_'.")
                return False

        print(f"Sucesso: Usuário '{valor}' válido!")
        return True