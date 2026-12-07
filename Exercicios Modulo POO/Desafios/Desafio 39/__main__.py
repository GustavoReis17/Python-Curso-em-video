"""
Desafio 039: Validadores de Dados (Polimorfismo e Type Hints)

Crie classes para validadores de dados.
- Classe abstrata 'Validador' com o método 'validar()'.
- Classes filhas 'Usuario', 'Email' e 'Senha' implementando lógicas estritas de parsing de strings.
"""

from Validador import validar_dado
from Usuario import Usuario
from Senha import Senha
from Email import Email
from rich import print

def main():
    print("\n--- TESTE DE USUÁRIO ---")
    # "Gustavo" agora falha por causa da letra maiúscula. "gustavo_123" passa!
    validar_dado(Usuario(), "Gustavo")
    validar_dado(Usuario(), "gustavo_123")

    print("\n--- TESTE DE SENHA ---")
    validar_dado(Senha(), "Gustavo1@")

    print("\n--- TESTE DE E-MAIL ---")
    validar_dado(Email(), "guguxreis@gmail.com")

if __name__ == "__main__":
    main()