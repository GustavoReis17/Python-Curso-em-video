from Funcionario import Funcionario

class Mensalista(Funcionario):
    def __init__(self, nome, salario_fixo):
        super().__init__(nome)
        # Criamos uma variável exclusiva para o Mensalista
        self.salario_fixo = salario_fixo

    def calcula_salario(self):
        # O bruto recebe diretamente o valor fixo combinado
        self.sal_bruto = self.salario_fixo
        return self.sal_bruto