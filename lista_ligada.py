# cada no guarda o dado e sabe quem vem antes e quem vem depois
class No:
    def __init__(self, dado):
        self.dado = dado
        self.ant = None
        self.prox = None


class ListaLigada:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.quantidade = 0

    def vazia_0146(self):
        return self.inicio is None

    def tamanho_0146(self):
        return self.quantidade

    def inserir_inicio_0146(self, dado):
        novo = No(dado)

        if self.inicio is None:
            self.inicio = novo
            self.fim = novo
        else:
            # o inicio muda por ultimo pra nao perder o resto da lista
            novo.prox = self.inicio
            self.inicio.ant = novo
            self.inicio = novo

        self.quantidade += 1

    def inserir_fim_0146(self, dado):
        novo = No(dado)

        if self.fim is None:
            self.inicio = novo
            self.fim = novo
        else:
            # ja tenho o fim guardado, nao precisa andar a lista toda
            novo.ant = self.fim
            self.fim.prox = novo
            self.fim = novo

        self.quantidade += 1

    def remover_inicio_0146(self):
        if self.inicio is None:
            raise IndexError("Remocao em lista vazia")

        removido = self.inicio
        self.inicio = removido.prox

        if self.inicio is None:
            # so tinha esse no, entao o fim fica vazio tambem
            self.fim = None
        else:
            self.inicio.ant = None

        removido.prox = None
        self.quantidade -= 1

        return removido.dado

    def remover_fim_0146(self):
        if self.fim is None:
            raise IndexError("Remocao em lista vazia")

        removido = self.fim
        # o ant ja mostra quem e o penultimo
        self.fim = removido.ant

        if self.fim is None:
            self.inicio = None
        else:
            self.fim.prox = None

        removido.ant = None
        self.quantidade -= 1

        return removido.dado

    def remover_0146(self, valor):
        no = self._localizar_0146(valor)

        if no is None:
            return False

        if no is self.inicio:
            self.remover_inicio_0146()
        elif no is self.fim:
            self.remover_fim_0146()
        else:
            # ta no meio, entao liga o de tras com o da frente
            no.ant.prox = no.prox
            no.prox.ant = no.ant
            no.ant = None
            no.prox = None
            self.quantidade -= 1

        return True

    def _localizar_0146(self, valor):
        atual = self.inicio

        while atual is not None:
            if atual.dado == valor:
                return atual
            atual = atual.prox

        return None

    def buscar_0146(self, valor):
        return self._localizar_0146(valor) is not None

    def ver_inicio_0146(self):
        if self.inicio is None:
            raise IndexError("Consulta em lista vazia")

        return self.inicio.dado

    def liberar_0146(self):
        atual = self.inicio

        while atual is not None:
            # guarda o proximo antes de soltar o no
            proximo = atual.prox
            atual.ant = None
            atual.prox = None
            atual = proximo

        self.inicio = None
        self.fim = None
        self.quantidade = 0

    def texto_0146(self):
        if self.inicio is None:
            return "inicio = NULL, fim = NULL, n = 0"

        texto = "NULL <- "
        atual = self.inicio

        while atual is not None:
            texto += "[" + str(atual.dado) + "]"
            texto += " <-> " if atual.prox is not None else " -> NULL"
            atual = atual.prox

        return (texto + "   (inicio = " + str(self.inicio.dado)
                + ", fim = " + str(self.fim.dado)
                + ", n = " + str(self.quantidade) + ")")
