from rich.table import Table
from rich import print

class Diario:
    def __init__(self, senha = '123'):
        # Atributos Privados (__) para impedir o acesso directo
        self.__senha = senha
        self.__segredos = []

    # ==========================================
    # GETTER (Acesso à lista)
    # ==========================================
    @property
    def escrever(self):
        # NOTA: Retornar a lista privada directamente quebra ligeiramente o encapsulamento,
        # pois quem receber a lista pode modificá-la fora da classe. O ideal seria
        # retornar uma cópia (return self.__segredos.copy())
        return self.__segredos

    # ==========================================
    # SETTER (Adicionar segredos)
    # ==========================================
    # Funciona como uma acção "d1.escrever = 'Mensagem'" em vez de "d1.escrever('Mensagem')"
    @escrever.setter
    def escrever(self, mensagem):
        self.__segredos.append(mensagem)

    # ==========================================
    # MÉTODO DE ACÇÃO (Leitura com Validação)
    # ==========================================
    def ler(self, senha_digitada):
        try:
            # Validação de segurança[cite: 37]
            if senha_digitada != self.__senha:
                # Levanta um erro que será capturado pelo bloco 'except'
                raise ValueError("Senha incorreta. Invasor detectado!")

            # Se a senha estiver correcta, desenha a tabela
            tabela = Table(title="🔒 Diario Aberto", show_lines=True)
            tabela.add_column("ID", justify="center", style="cyan")
            tabela.add_column("Conteúdo Secreto", style="magenta")

            # Itera sobre os segredos, gerando um ID automático a partir do 1
            for id_msg, mensagem in enumerate(self.__segredos, start=1):
                tabela.add_row(str(id_msg), mensagem)

            print(tabela)
            return self.__segredos

        except ValueError as erro:
            # Exibe o erro formatado a vermelho
            print(f"[bold red]ALERTA: {erro}[/bold red]")
            return None