# deque feito usando a lista ligada
from lista_ligada import ListaLigada


class Deque:
    # a frente e o inicio da lista e tras e o fim, da pra mexer nos dois lados

    def __init__(self):
        self.lista = ListaLigada()

    def inserir_frente_0146(self, dado):
        self.lista.inserir_inicio_0146(dado)

    def inserir_tras_0146(self, dado):
        self.lista.inserir_fim_0146(dado)

    def remover_frente_0146(self):
        return self.lista.remover_inicio_0146()

    def remover_tras_0146(self):
        return self.lista.remover_fim_0146()

    def vazia_0146(self):
        return self.lista.vazia_0146()

    def tamanho_0146(self):
        return self.lista.tamanho_0146()

    def liberar_0146(self):
        self.lista.liberar_0146()

    def texto_0146(self):
        return self.lista.texto_0146()
