"""Marco 1 - Lista duplamente ligada (estrutura base). Matricula final 0146.

Nenhuma lista nativa do Python e usada: os dados ficam em objetos No,
ligados entre si por referencias (que fazem o papel dos ponteiros).
"""


class No:
    """Uma caixa da lista: guarda o dado e aponta para os dois vizinhos."""

    def __init__(self, dado):
        self.dado = dado
        self.ant = None   # no anterior (None = NULL)
        self.prox = None  # proximo no  (None = NULL)


class ListaLigada:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self.quantidade = 0

    def vazia_0146(self):
        return self.inicio is None

    def tamanho_0146(self):
        return self.quantidade

    # ---------------------------------------------------------- insercao
    def inserir_inicio_0146(self, dado):
        """O(1): o novo no passa a ser o inicio."""
        novo = No(dado)
        if self.inicio is None:        # lista vazia: ele e inicio e fim
            self.inicio = novo
            self.fim = novo
        else:
            novo.prox = self.inicio    # 1. novo aponta para o antigo inicio
            self.inicio.ant = novo     # 2. antigo inicio aponta de volta
            self.inicio = novo         # 3. so agora o inicio muda
        self.quantidade += 1

    def inserir_fim_0146(self, dado):
        """O(1): o ponteiro fim evita percorrer a lista."""
        novo = No(dado)
        if self.fim is None:
            self.inicio = novo
            self.fim = novo
        else:
            novo.ant = self.fim
            self.fim.prox = novo
            self.fim = novo
        self.quantidade += 1

    # ----------------------------------------------------------- remocao
    def remover_inicio_0146(self):
        """O(1): remove o primeiro no e devolve o dado dele."""
        if self.inicio is None:
            raise IndexError("remocao em estrutura vazia")
        removido = self.inicio
        self.inicio = removido.prox
        if self.inicio is None:        # era o unico no: fim tambem zera
            self.fim = None
        else:
            self.inicio.ant = None
        removido.prox = None           # solta o no removido
        self.quantidade -= 1
        return removido.dado

    def remover_fim_0146(self):
        """O(1): o ponteiro ant da o penultimo no diretamente."""
        if self.fim is None:
            raise IndexError("remocao em estrutura vazia")
        removido = self.fim
        self.fim = removido.ant
        if self.fim is None:           # era o unico no: inicio tambem zera
            self.inicio = None
        else:
            self.fim.prox = None
        removido.ant = None
        self.quantidade -= 1
        return removido.dado

    def remover_0146(self, valor):
        """O(n): remove a primeira ocorrencia. Devolve True se removeu."""
        no = self._localizar_0146(valor)
        if no is None:
            return False
        if no is self.inicio:
            self.remover_inicio_0146()
        elif no is self.fim:
            self.remover_fim_0146()
        else:                          # no do meio: liga os dois vizinhos
            no.ant.prox = no.prox
            no.prox.ant = no.ant
            no.ant = None
            no.prox = None
            self.quantidade -= 1
        return True

    # ---------------------------------------------------------- consulta
    def _localizar_0146(self, valor):
        """Uso interno: devolve o No que contem o valor, ou None."""
        atual = self.inicio
        while atual is not None:
            if atual.dado == valor:
                return atual
            atual = atual.prox
        return None

    def buscar_0146(self, valor):
        """O(n): True se o valor esta na lista."""
        return self._localizar_0146(valor) is not None

    def ver_inicio_0146(self):
        """O(1): devolve o primeiro dado sem remover."""
        if self.inicio is None:
            raise IndexError("consulta em estrutura vazia")
        return self.inicio.dado

    # --------------------------------------------------------- liberacao
    def liberar_0146(self):
        """O(n): desfaz todas as ligacoes.

        Python nao tem free(): um no sem nenhuma referencia e liberado
        pelo interpretador. Por isso cortamos ant e prox de cada um.
        """
        atual = self.inicio
        while atual is not None:
            proximo = atual.prox       # guarda antes de cortar a ligacao
            atual.ant = None
            atual.prox = None
            atual = proximo
        self.inicio = None
        self.fim = None
        self.quantidade = 0

    def texto_0146(self):
        """Desenho da lista, usado na demonstracao."""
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
