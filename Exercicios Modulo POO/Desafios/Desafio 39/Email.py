from Validador import Validador
from rich import print

class Email(Validador):
    def validar(self, valor: str) -> bool:
        # Regras de Negócio do E-mail:
        simbolos_permitidos = "_-@.#$!%*?"
        posicao_arroba = valor.find('@')
        ultimo_ponto = valor.rfind('.')
        tld = valor[ultimo_ponto + 1:]

        # 1. Deve conter uma única @
        if valor.count('@') != 1:
            print('Erro: Deve haver exatamente um @ no email.')
            return False

        # 2. Usuário pode conter letras, números e alguns símbolos
        if any(not letra.isalnum() and letra not in simbolos_permitidos for letra in valor):
            print("Erro: Você usou um caractere especial não permitido!")
            return False

        # 3. Os domínios contêm pontos (garante que há um ponto depois da @)
        if ultimo_ponto == -1 or ultimo_ponto < posicao_arroba:
            print("Erro: O domínio precisa conter um ponto depois do @.")
            return False

        # 4. O TLD encerra com ponto e pelo menos 2 letras
        if len(tld) < 2 or not tld.isalpha():
            print("Erro: O domínio final deve ter pelo menos 2 letras (ex: .com, .br).")
            return False

        print(f"Sucesso: E-mail '{valor}' válido!")
        return True