"""
Desafio 030: Gestor de Senhas SHA-256 (Encapsulamento e Segurança)

Crie uma classe que gerencie a hash SHA256 de uma senha.
A classe 'Credencial' deve ter:
- O atributo privado '__hash'.
- A propriedade '@senha' para encapsulamento.
- O método 'validar(chave)' para verificar tentativas de acesso.
"""

from rich import print, inspect
from Senha import Credencial


def main():
    # Instanciamos a credencial do utilizador
    c1 = Credencial()

    # Ao fazer esta atribuição, o setter é accionado e converte "1234"
    # num hash gigantesco imediatamente. A string "1234" é descartada.
    c1.senha = "1234"

    # Podes usar o inspect para confirmar que o __hash foi guardado:
    # inspect(c1, private=True, methods=True)

    print("\n--- TESTANDO A VALIDAÇÃO ---")

    # Teste Positivo (A senha correcta passará pelo processo e os hashes vão coincidir)
    c1.validar("1234")

    # Teste Negativo (A senha errada gerará um hash completamente diferente)
    c1.validar("senha_errada")


if __name__ == "__main__":
    main()