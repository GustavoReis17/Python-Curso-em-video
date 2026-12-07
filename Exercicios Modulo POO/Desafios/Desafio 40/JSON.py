from Exportar import Exportar
from json import dumps


class JSON(Exportar):
    # Implementa a conversão de objetos para formato JSON.
    def exportar(self, dados):
        lista = []
        for item in dados:
            # A MÁGICA DA INTROSPECÇÃO:
            # item.__dict__ pega em todos os atributos do objeto e transforma-os
            # num dicionário padrão do Python automaticamente (ex: {'nome': 'Gustavo', ...})
            lista.append(item.__dict__)

        # O dumps converte a lista de dicionários numa string JSON formatada.
        # ensure_ascii=False garante que os acentos portugueses não fiquem desconfigurados.
        txt = dumps(lista, ensure_ascii=False, indent=2)
        return txt