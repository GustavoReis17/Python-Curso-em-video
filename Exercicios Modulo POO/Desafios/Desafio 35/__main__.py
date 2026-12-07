"""
Desafio 035: Simulador de Ficheiros (Herança, Abstração e Propriedades)

Crie um simulador que gerencie a abertura de diferentes tipos de arquivos.
- Classe abstrata 'Arquivo' com atributos 'nome', '_extensao', 'tamanho',
  propriedade '@nome_completo' e método 'abrir()'.
- Classes filhas 'PDF' e 'DOC' implementando o comportamento específico.
"""

from Doc import DOC
from Excel import Excel
from PDF import PDF


def main():
    # Instanciamos os ficheiros passando o tamanho em Bytes
    # A classe mãe encarrega-se de converter os 1.300.000 bytes para 1.3 MB.
    d = DOC('prova', 1300000)
    d.abrir_arquivo()

    e = Excel('planilha', 25000000)
    e.abrir_arquivo()

    p = PDF('contrato', 47000000)
    p.abrir_arquivo()


if __name__ == '__main__':
    main()