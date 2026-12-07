"""
Desafio 033: Herança e Propriedades Calculadas

Implemente a seguinte estrutura de diagrama de classes.
- Classe abstrata 'Pessoa' com atributos protegidos e uma propriedade de idade calculada.
- Classe filha 'Aluno' com validação de cursos baseada numa lista de cursos oficiais.
"""

from Aluno import Aluno
from rich import print


def main():
    # A string "   DSA  " vai ser limpa e formatada automaticamente pelo 
    # método .strip().title() dentro do setter da classe Aluno!
    novo_aluno = Aluno("Gustavo", 2005, "   DSA  ")

    print("\n--- DADOS NO SISTEMA ---")
    print(f"👤 Nome: {novo_aluno.nome}")
    print(f"📅 Nascimento: {novo_aluno.nascimento}")

    # A magia da Herança: chamamos a propriedade 'idade' através do objeto novo_aluno, 
    # mas quem faz o cálculo usando a biblioteca datetime é a classe mãe (Pessoa)!
    print(f"🎂 Idade (Calculada): {novo_aluno.idade} anos")
    print(f"🎓 Curso: {novo_aluno.curso}")


if __name__ == '__main__':
    main()