"""
Desafio 040: Exportador de Dados (JSON e XML)

Implemente um exportador de dados funcional para JSON e XML usando
o padrão Strategy e Introspecção de Objectos.
"""

from Usuarios import Usuario
from Aluno import Aluno
from Exportar import exportar_dados
from XML import XML
from JSON import JSON


def main():
    # 1. Criação de listas de objetos independentes
    u = [
        Usuario('Gustavo', 'guguxreis@gmail.com'),
        Usuario('Ana', 'anasilva@hotmail.com')
    ]
    a = [
        Aluno('Rodrigo', 'DSA', '7 Periodo'),
        Aluno('Vitor', 'EFI', '4 Periodo')
    ]

    # 2. Injeção de Dependência em Acção:
    # Exportamos os Utilizadores usando o formato XML
    exportar_dados(XML(), u)

    print('-' * 50)

    # Exportamos os Alunos usando o formato JSON
    exportar_dados(JSON(), a)


if __name__ == '__main__':
    main()