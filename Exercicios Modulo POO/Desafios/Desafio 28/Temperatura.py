class Termostato:
    def __init__(self):
        # O duplo sublinhado (__) torna o atributo PRIVADO (Name Mangling).
        # Isto significa que ele não pode (ou não deve) ser acedido ou alterado
        # directamente fora da classe (ex: t1.__temperatura = 50 vai falhar).
        self.__temperatura = 24

    # ==========================================
    # GETTER (Aceder ao valor)
    # ==========================================
    # O decorador @property transforma este método num "atributo virtual".
    # Permite ler o valor privado de forma limpa: print(t1.temperatura)
    @property
    def temperatura(self):
        return self.__temperatura

    # ==========================================
    # SETTER (Alterar o valor de forma segura)
    # ==========================================
    # Este método é chamado automaticamente quando tentas atribuir um valor
    # (ex: t1.temperatura = 20). Ele actua como um "segurança" na porta do atributo.
    @temperatura.setter
    def temperatura(self, temp):
        # 1. Regra de Negócio: O incremento deve ser de 0.5ºC.
        if temp % 0.5 == 0:

            # 2. Regra de Negócio: A temperatura deve estar entre o mínimo (16) e o máximo (30).
            if 16 <= temp <= 30:
                self.__temperatura = temp

            # Se tentar colocar menos de 16, o termostato bloqueia no mínimo.
            elif temp < 16:
                self.__temperatura = 16

            # Se tentar colocar mais de 30, o termostato bloqueia no máximo.
            elif temp > 30:
                self.__temperatura = 30
        else:
            # Rejeita valores que não respeitem o incremento de 0.5 (ex: 20.3)
            print('Você digitou uma temperatura inválida')

    # ==========================================
    # PROPRIEDADE FORMATADA (Apenas Leitura)
    # ==========================================
    # Um getter que já devolve a string formatada para facilitar o print da interface.
    @property
    def ftemperatura(self):
        return f'{self.__temperatura}°C'