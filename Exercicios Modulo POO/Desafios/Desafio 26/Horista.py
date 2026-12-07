from Funcionario import Funcionario

class Horista(Funcionario):
    def __init__(self, nome, horast, valorh):
        # Ligamos para a classe mãe mandando apenas o nome
        super().__init__(nome)

        # Guardamos as coisas específicas do Horista
        self.horas_trab = horast
        self.valor_hora = valorh

    def calcula_salario(self):
        # Fazemos a conta e ATUALIZAMOS a variável 'sal_bruto' que a mãe criou[cite: 24]
        self.sal_bruto = self.horas_trab * self.valor_hora
        return self.sal_bruto