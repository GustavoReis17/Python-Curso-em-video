"""
Desafio 019: Simulador de Leitura de Livro

Crie a classe Livro, que vai simular a passagem de páginas de um livro, 
considerando também se o usuário chegou ao fim da leitura[cite: 4].
"""

# Importando o 'print' estilizado da biblioteca 'rich'
from rich import print
# Importando a biblioteca 'time' para usar o 'sleep' e criar o efeito de tempo passando
import time


class Livro:
    # Método Construtor: Define o estado inicial do livro no momento em que o pegamos
    def __init__(self, titulo, paginas):
        self.titulo = titulo
        self.paginas = paginas
        # Todo livro começa na página 1 por padrão
        self.paginas_atual = 1

        # Feedback visual imediato ao instanciar o objeto
        print(
            f'Voce acabou de abrir o livro: [bold purple]{self.titulo}[/] que contém [bold yellow]{self.paginas}[/] páginas no total')
        print('Você está na pagina 1 do livro\n')

    # Método que simula a ação de ler (avançar páginas)
    def avancar_livro(self, paglida):
        # 1. TRAVA DE SEGURANÇA: Impede que o usuário leia mais páginas do que o livro possui.
        # Se a página atual + as páginas que ele quer ler ultrapassarem o total...
        if self.paginas_atual + paglida > self.paginas:
            # ...ajustamos a quantidade a ser lida apenas para o que falta para acabar.
            paglida = self.paginas - self.paginas_atual

        # Se ainda houver páginas para ler (paglida > 0)
        if paglida > 0:

            # 2. O laço (loop) que vai "virar" cada página, uma por uma.
            # Usamos o '_' porque não precisamos do valor do contador, só queremos repetir a ação.
            for _ in range(paglida):
                self.paginas_atual += 1

                # 3. A MÁGICA VISUAL: 
                # end=" " -> proíbe o Python de pular linha após o print.
                # flush=True -> força o terminal a imprimir na tela IMEDIATAMENTE, 
                # contornando o buffer padrão do sistema operacional.
                print(f"Pág{self.paginas_atual} ►", end=" ", flush=True)

                # 4. Pausa a execução por 0.4 segundos para dar o efeito visual de "leitura"
                time.sleep(0.4)

            # O print final com o resumo da sessão de leitura.
            # Como usamos 'end=" "' no loop, o \n no começo deste texto ajuda a quebrar a linha.
            print(f"\n[cyan]Você avançou {paglida} páginas e agora está na página {self.paginas_atual}[/]\n")

            # 5. VERIFICAÇÃO DE FIM DE LIVRO: Checa se a página atual atingiu o total de páginas
            if self.paginas_atual == self.paginas:
                print("[bold green]Parabéns! Você chegou à última página e terminou o livro! 🏆[/]")

        # Se a pessoa chamar o método, mas já estiver na última página (paglida = 0)
        else:
            print("[bold green]Você já terminou de ler este livro![/]")


# ==========================================
# CÓDIGO DE TESTE (INSTANCIAÇÃO E USO)
# ==========================================

# 1. Cria um novo objeto livro
livro = Livro('O codigo Da Vinci', 20)

# 2. Lê as primeiras 10 páginas (vai parar na pág 11)
livro.avancar_livro(10)

# 3. Lê mais 5 páginas (vai parar na pág 16)
livro.avancar_livro(5)

# 4. Tenta ler mais 10 páginas.
# A trava de segurança vai ativar, pois só faltam 4 páginas para acabar o livro (20 - 16).
# Ele lerá apenas as 4 faltantes e exibirá a mensagem de fim de livro.
livro.avancar_livro(10)