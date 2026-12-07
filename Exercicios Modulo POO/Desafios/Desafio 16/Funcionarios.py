"""
Desafio 016: Cadastro e Apresentação de Funcionário

Crie a classe Funcionario, onde podemos cadastrar nome, setor e cargo[cite: 2].
Crie também um método que permita ao Funcionário se apresentar[cite: 2].
"""

# Importando a função 'print' da biblioteca 'rich' para estilizar o terminal
# com cores e emojis, substituindo o print padrão do Python.
from rich import print


# Definição da Classe: O "molde" para criar objetos do tipo Funcionario
class Funcionario:

    # Método Construtor (__init__): É executado automaticamente sempre que um
    # novo funcionário é criado. Ele inicializa os atributos do objeto.
    def __init__(self, nome, setor, cargo):
        # self representa a instância atual do objeto.
        # Aqui estamos dizendo: "O nome, setor e cargo DESTE objeto específico
        # serão os valores passados como parâmetro".
        self.nome = nome
        self.setor = setor
        self.cargo = cargo

    # Método de Ação: Uma função que pertence à classe.
    # O 'self' permite que o método acesse os atributos (nome, cargo, setor) do objeto.
    def apresentacao(self):
        # Utilizando f-string combinada com a marcação do 'rich' para injetar
        # as variáveis (self.nome, etc), aplicar cores ([blue], [cyan], [yellow])
        # e adicionar um emoji (:handshake:).
        print(
            f'Olá :handshake:, Sou [blue]{self.nome}[/] e sou [cyan]{self.cargo}[/] do setor de [yellow]{self.setor}[/] da empresa Tocantins informatica')


# ==========================================
# CÓDIGO DE TESTE (INSTANCIAÇÃO)
# ==========================================

# Criando um objeto (instância) da classe Funcionario chamado 'f1'.
# Passamos os argumentos na mesma ordem definida no __init__.
f1 = Funcionario('Gustavo', 'TI', 'Suporte')

# Chamando o método para o funcionário 'f1' executar a sua ação.
f1.apresentacao()