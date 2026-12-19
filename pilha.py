# pilha feita usando a lista ligada
from lista_ligada import ListaLigada


class Pilha:
    # o topo e o inicio da lista, o ultimo que entra e o primeiro que sai

    def __init__(self):
        self.lista = ListaLigada()

    def empilhar_0146(self, dado):
        self.lista.inserir_inicio_0146(dado)

    def desempilhar_0146(self):
        return self.lista.remover_inicio_0146()

    def topo_0146(self):
        return self.lista.ver_inicio_0146()

    def vazia_0146(self):
        return self.lista.vazia_0146()

    def tamanho_0146(self):
        return self.lista.tamanho_0146()

    def liberar_0146(self):
        self.lista.liberar_0146()

    def texto_0146(self):
        return self.lista.texto_0146()
