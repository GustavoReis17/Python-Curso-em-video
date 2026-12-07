"""
Desafio 037: Sistema de Mensagens Padronizadas (Herança e UI)

Implemente um sistema de mensagens padronizadas usando orientação a objetos.
- Classe 'Mensagem' com atributos protegidos 'mensagem', 'tipo', 'icone' e método 'mostrar()'.
- Classes filhas 'Erro' e 'Alerta' (Aviso) que herdam e customizam a aparência.
"""

from Mensagem import Mensagem
from Erro import Erro
from Alerta import Alerta


def main():
    # Instanciamos cada tipo de mensagem e chamamos o método mostrar().
    # Graças à herança, não precisamos de reescrever o método mostrar() nas classes filhas,
    # elas simplesmente usam a lógica da classe mãe, mas com as suas próprias cores e ícones!

    Alerta('Olá Gafanhoto, atenção a este detalhe.').mostrar()
    Erro('Olá Gafanhoto, o sistema falhou.').mostrar()

    # A classe base funciona como uma mensagem genérica
    Mensagem('Olá Gafanhoto, esta é uma mensagem normal.').mostrar()


if __name__ == '__main__':
    main()