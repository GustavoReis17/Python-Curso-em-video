from Exportar import Exportar
import xml.etree.ElementTree as ET


class XML(Exportar):
    # Implementa a conversão de objetos para formato XML.
    def exportar(self, dados):
        # Descobre o nome da classe do primeiro objeto da lista de forma dinâmica (ex: 'usuario' ou 'aluno').
        nome = dados[0].__class__.__name__.lower()

        # Cria a tag raiz do XML: <dados>
        pai = ET.Element('dados')

        for item in dados:
            # Cria um "filho" com o nome da classe. Ex: <usuario>
            filho = ET.SubElement(pai, nome)

            # Percorre todos os atributos do objeto automaticamente
            for key, value in item.__dict__.items():
                # Cria a tag "neta" com o nome do atributo. Ex: <nome> ou <email>
                neto = ET.SubElement(filho, key)
                # Preenche o valor dentro da tag. Ex: <nome>Gustavo</nome>
                neto.text = str(value)

        # ET.indent formata o XML com quebras de linha e espaços (requer Python 3.9+)
        ET.indent(pai, space='   ')

        # Converte a árvore de elementos numa string XML válida e legível
        txt = ET.tostring(pai, encoding='unicode', xml_declaration=True)
        return txt