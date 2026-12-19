# fila feita usando a lista ligada
from lista_ligada import ListaLigada


class Fila:
    # entra pelo fim e sai pelo inicio, o primeiro que entra e o primeiro que sai

    def __init__(self):
        self.lista = ListaLigada()

    def enfileirar_0146(self, dado):
        self.lista.inserir_fim_0146(dado)

    def desenfileirar_0146(self):
        return self.lista.remover_inicio_0146()

    def vazia_0146(self):
        return self.lista.vazia_0146()

    def tamanho_0146(self):
        return self.lista.tamanho_0146()

    def liberar_0146(self):
        self.lista.liberar_0146()

    def texto_0146(self):
        return self.lista.texto_0146()
