import hashlib
from rich import print


# Classe que gerencia a hash SHA256 de uma senha
class Credencial:
    def __init__(self):
        # Atributo privado para guardar apenas o hash, nunca a senha original.
        self.__hash = ''

    # ==========================================
    # GETTER (Acesso à propriedade)
    # ==========================================
    @property
    def senha(self):
        # Retorna o hash armazenado. Em sistemas extremamente rigorosos,
        # a senha nem sequer tem um getter, mas aqui mantemos para inspecção.
        return self.__hash

    # ==========================================
    # SETTER (A Mágica da Criptografia)
    # ==========================================
    @senha.setter
    def senha(self, senha):
        # 1. Converte a string (texto) em bytes, requisito para o hashlib.
        senha_em_bytes = senha.encode('utf-8')

        # 2. Gera o Hash SHA-256 e converte-o para o formato hexadecimal legível.
        senha_hash = hashlib.sha256(senha_em_bytes).hexdigest()

        # 3. Guarda apenas o hash gerado no atributo privado.
        self.__hash = senha_hash
        print("[blue]Log: Senha processada e criptografada com sucesso.[/blue]")

    # ==========================================
    # MÉTODO DE VALIDAÇÃO
    # ==========================================
    def validar(self, chave):
        # Para validar, não desencriptamos o hash guardado (é impossível com SHA-256).
        # Em vez disso, aplicamos a mesma transformação à tentativa do utilizador e
        # comparamos se os dois hashes gerados são idênticos.
        tentativa_hash = hashlib.sha256(chave.encode('utf-8')).hexdigest()

        if tentativa_hash == self.__hash:
            print("[bold green]Senha válida com sucesso[/]")
            return True
        else:
            print("[bold red]Senha inválida[/]")
            return False