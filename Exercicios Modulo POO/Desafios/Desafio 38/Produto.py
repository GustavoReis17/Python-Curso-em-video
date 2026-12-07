# A classe Produto existe independentemente do Carrinho.
class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco