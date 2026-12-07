from rich import print


class Caneta:
    """
    Classe Caneta: Gerencia cores, estado (tampa) e escrita colorida.
    Demonstra validação com dicionários e controle de estado booleano.
    """

    def __init__(self, cor):
        # 1. Armazena o nome original para exibição ao usuário
        self.cor_original = cor

        # 2. Limpeza de dados (Sanitização)
        cor_limpa = cor.lower().strip()

        # 3. Dicionário de Tradução: A ponte entre Português e o sistema Rich (Inglês)
        dicionario_cores = {
            "vermelha": "red",
            "amarela": "yellow",
            "verde": "green",
            "azul": "blue",
            "roxo": "purple"
        }

        # --- 🛡️ SEGURANÇA DA PORTA (Validação) ---
        # Verifica se a cor existe nas chaves do dicionário antes de prosseguir
        if cor_limpa not in dicionario_cores:
            # O 'raise' interrompe o programa se o dado for inválido (Fail-Fast)
            raise ValueError(f"❌ Erro: A cor '{cor_limpa}' não existe. Tente outra.")

        # 4. MEMÓRIA DO OBJETO: Salva a cor em inglês para usar nas tags do Rich
        self.cor_ingles = dicionario_cores[cor_limpa]

        # 5. ESTADO INICIAL: Toda caneta nasce obrigatoriamente tampada
        self.tampada = True

    def destampar(self):
        """Muda o estado lógico da caneta para permitir a escrita."""
        self.tampada = False
        print(f"A caneta {self.cor_original} foi destampada! 🔓")

    def escrever(self, frase):
        """
        Executa a ação de escrever se, e somente se, a caneta estiver aberta.
        Usa f-strings dinâmicas para aplicar a cor salva no __init__.
        """
        if self.tampada == True:
            # Bloqueio de segurança: impede a ação se o estado for 'Tampada'
            print(f"❌ Erro: A Caneta [{self.cor_ingles}]{self.cor_original}[/] ainda está tampada!")
        else:
            # Sucesso: A cor aplicada na tag [] vem direto da memória self.cor_ingles
            print(f"[{self.cor_ingles}]{frase}[/]")


# ==========================================
# --- TESTANDO O SISTEMA (Fluxo de Execução) ---
# ==========================================

# Criando instâncias (objetos) independentes
c1 = Caneta("vermelha")
c2 = Caneta("verde")

# TESTE 1: Tentativa de erro (Escrever com caneta fechada)
c2.escrever("Olá mundo!")

# TESTE 2: Fluxo correto para a Caneta 1
c1.destampar()
c1.escrever("Além do horizonte!")

# TESTE 3: Fluxo correto para a Caneta 2
c2.destampar()
c2.escrever("Mundo!")

# NOTA DE SEGURANÇA:
# Se o usuário tentar: c3 = Caneta("amarelaa"), o 'raise' no __init__
# impedirá que a caneta seja criada, protegendo a integridade do sistema.