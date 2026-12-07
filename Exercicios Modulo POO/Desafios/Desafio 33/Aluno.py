from Pessoa import Pessoa


class Aluno(Pessoa):
    # Atributo de Classe: Esta lista pertence à estrutura geral da classe Aluno
    # e é partilhada por todas as instâncias (alunos) criadas.
    cursos_oficiais = ["Python", "Banco De Dados", "Dsa", "Inteligência Artificial"]

    def __init__(self, nome, nascimento, curso_desejado):
        # Envia o nome e o nascimento para a classe mãe (Pessoa) inicializar
        super().__init__(nome, nascimento)

        # Chama o setter do curso para validar a entrada imediatamente.
        self.curso = curso_desejado

    # Método para adicionar novos cursos ao catálogo.
    def add_curso(self, novo_curso):
        # Tratamento de dados: remove espaços extra e coloca iniciais em maiúsculas
        curso_tratado = novo_curso.strip().title()

        if curso_tratado not in self.cursos_oficiais:
            self.cursos_oficiais.append(curso_tratado)
            print(f"📚 Catálogo atualizado! Novo curso '{curso_tratado}' adicionado à escola.")
        else:
            print(f"⚠️ O curso '{curso_tratado}' já existe no catálogo.")

    # Getter do curso.
    @property
    def curso(self):
        return self._curso

    # Setter com validação de regra de negócio.
    # O aluno só é matriculado se o curso existir na lista oficial.
    @curso.setter
    def curso(self, novo_curso):
        curso_tratado = novo_curso.strip().title()

        if curso_tratado in self.cursos_oficiais:
            self._curso = curso_tratado
        else:
            self._curso = None
            print(
                f"❌ Matrícula Negada: O curso '{curso_tratado}' não existe. Adicione-o ao catálogo primeiro com add_curso()!")