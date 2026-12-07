class Carrinho:
    def __init__(self):
        # Relação de Agregação: O Carrinho "tem" uma lista de 0 a N Produtos.
        self.produtos = []

    # ==========================================
    # PROPRIEDADE CALCULADA (Total)
    # ==========================================
    @property
    def total(self):
        # A propriedade @total exigida pelo diagrama soma os preços dinamicamente.
        return sum([p.preco for p in self.produtos])

    # ==========================================
    # SOBRECARGA DO OPERADOR SOMA (+)
    # ==========================================
    def __add__(self, produto):
        # O método mágico __add__ ensina o Python a como somar um Carrinho com um Produto.
        self.produtos.append(produto)

        # Retornar 'self' é o grande segredo para permitir o encadeamento matemático!
        # Sem isto, fazer (c1 + p1 + p2) daria erro após a primeira soma.
        return self

    # ==========================================
    # RENDERIZAÇÃO VISUAL (RICH)
    # ==========================================
    def __rich__(self):
        texto_final = f"{'-' * 50}\n"

        for p in self.produtos:
            linha = f'Produto: {p.nome} | Valor: R$ {p.preco:.2f}'
            # Tratamento de string para converter o ponto decimal para vírgula
            linha_formatada = linha.replace(".", ",")
            texto_final += f"{linha_formatada}\n"

        texto_final += f"{'-' * 50}\n"

        # Utilização da propriedade @total criada acima
        linha_total = f'Valor total: R$ {self.total:.2f}'
        total_formatado = linha_total.replace(".", ",")
        texto_final += total_formatado

        return texto_final