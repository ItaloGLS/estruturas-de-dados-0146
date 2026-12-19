"""Marco 2 - Pilha (LIFO) que reutiliza a ListaLigada por composicao."""
from lista_ligada import ListaLigada


class Pilha:
    """O topo e o INICIO da lista: todas as operacoes sao O(1)."""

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
