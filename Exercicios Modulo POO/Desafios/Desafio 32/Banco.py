from rich import print
from rich.table import Table
import hashlib
from rich.prompt import Prompt
import pwinput


# Aprimora o exercício da ContaBancária aplicando conceitos de encapsulamento.
class Conta_Bancaria:
    def __init__(self, id_conta, titular, saldo=0.0, senha=None):
        # Atributos protegidos (_)
        self._id = id_conta
        self._titular = titular
        # Atributos estritamente privados (__)
        self.__saldo = float(saldo)

        if senha is None:
            # Chama o método interno para pedir a senha ao utilizador
            self.senha = self.pede_senha()
        else:
            self.senha = senha

        print("[green]Conta configurada com sucesso![/green]\n")

    # ==========================================
    # INPUT MASCARADO
    # ==========================================
    def pede_senha(self):
        print("[bold cyan]Digite uma senha para a conta: [/bold cyan]", end="")
        # A biblioteca pwinput substitui a digitação por '*' na tela
        senha_digitada = pwinput.pwinput(prompt="", mask="*")
        return senha_digitada

    # ==========================================
    # GETTERS E SETTERS PÚBLICOS
    # ==========================================
    @property
    def nome(self):
        return self._titular

    @nome.setter
    def nome(self, novo_nome):
        self._titular = novo_nome

    # ==========================================
    # SEGURANÇA (SETTER QUE GERA HASH)
    # ==========================================
    @property
    def senha(self):
        return self.__hash

    @senha.setter
    def senha(self, nova_senha):
        # Intercepta a senha limpa e converte-a para hash SHA-256 imediatamente
        senha_em_bytes = nova_senha.encode('utf-8')
        self.__hash = hashlib.sha256(senha_em_bytes).hexdigest()
        print("[blue]Log: Senha processada e criptografada com sucesso.[/blue]")

    def validar_senha(self, chave):
        # Transforma a tentativa do utilizador no mesmo formato para comparação
        tentativa_hash = hashlib.sha256(chave.encode('utf-8')).hexdigest()
        return tentativa_hash == self.__hash

    # ==========================================
    # MÉTODOS DE AÇÃO (INTERAÇÃO COM O SALDO PRIVADO)
    # ==========================================
    def depositar(self, valor):
        valor = float(valor)
        if valor > 0:
            self.__saldo += valor
            print(f'[bold green]Deposito: R${valor:.2f} atualizado na conta {self._id}[/bold green]')
        else:
            # Protege a classe contra comportamentos inesperados (depósito negativo)
            print('[bold red]Você não pode depositar valores negativos.[/bold red]')

    def sacar(self, valor):
        valor = float(valor)
        # Permite até 3 tentativas de introduzir a palavra-passe
        for i in range(3):
            print(f"[bold cyan]Digite a senha para sacar (Tentativa {i + 1}/3): [/bold cyan]", end="")
            chave_digitada = pwinput.pwinput(prompt="", mask="*")

            if self.validar_senha(chave_digitada):
                # Regras de Negócio do Saque
                if valor > self.__saldo:
                    print('[bold red]Saldo insuficiente.[/bold red]')
                elif valor <= 0:
                    print('[bold red]Você não pode sacar valores negativos ou zero.[/bold red]')
                else:
                    # Só altera o atributo privado se todas as regras passarem[cite: 48]
                    self.__saldo -= valor
                    print(f'[bold green]Saque de R${valor:.2f} realizado com sucesso na conta {self._id}.[/bold green]')

                # Se a senha estava correta (mesmo que sem saldo), termina o processo e sai da função
                return
            else:
                print(f"[bold red]🔒 Senha incorreta! Tente novamente.\n[/bold red]")

        # Se falhar as 3 vezes seguidas no loop
        print("[bold white on red] 🚨 ACESSO BLOQUEADO: Limite de tentativas excedido! [/bold white on red]\n")

    def status(self):
        tabela = Table(title=f'🏦 Conta de {self._titular}')
        tabela.add_column('ID', justify='center', style='cyan')
        tabela.add_column('Nome', justify='center', style='cyan')
        tabela.add_column('Saldo', justify='center', style='green')
        tabela.add_row(str(self._id), self._titular, f'R$ {self.__saldo:.2f}'.replace('.', ','))
        print(tabela)