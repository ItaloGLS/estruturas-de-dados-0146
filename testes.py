# testes das estruturas, rodar com: python testes.py
from deque_ligado import Deque
from fila import Fila
from lista_ligada import ListaLigada
from pilha import Pilha


def conferir_0146(lista, esperado):
    # anda pela lista conferindo os dados, o ant, o fim e a quantidade
    ida = ""
    atual = lista.inicio
    anterior = None
    contagem = 0
    while atual is not None:
        assert atual.ant is anterior, "ponteiro ant incorreto"
        ida += str(atual.dado) + " "
        anterior = atual
        atual = atual.prox
        contagem += 1
    assert lista.fim is anterior, "ponteiro fim incorreto"
    assert ida.strip() == esperado, "esperado " + esperado + ", veio " + ida
    assert lista.tamanho_0146() == contagem, "contagem incorreta"


def deve_falhar_0146(operacao):
    try:
        operacao()
    except IndexError:
        return
    raise AssertionError("deveria ter recusado a estrutura vazia")


def testar_lista_0146():
    lista = ListaLigada()
    conferir_0146(lista, "")
    deve_falhar_0146(lista.remover_inicio_0146)
    deve_falhar_0146(lista.remover_fim_0146)
    deve_falhar_0146(lista.ver_inicio_0146)

    # esvazia a lista com um no so, de tres jeitos
    lista.inserir_inicio_0146(10)
    assert lista.remover_fim_0146() == 10
    conferir_0146(lista, "")
    lista.inserir_fim_0146(10)
    assert lista.remover_inicio_0146() == 10
    conferir_0146(lista, "")
    lista.inserir_fim_0146(10)
    assert lista.remover_0146(10)
    conferir_0146(lista, "")

    # usa a lista de novo e remove do meio, do fim e do inicio
    lista.inserir_fim_0146(10)
    lista.inserir_fim_0146(11)
    lista.inserir_fim_0146(14)
    lista.inserir_fim_0146(16)
    conferir_0146(lista, "10 11 14 16")
    assert lista.buscar_0146(14)
    assert not lista.buscar_0146(99)
    assert not lista.remover_0146(99)
    assert lista.remover_0146(11)
    conferir_0146(lista, "10 14 16")
    assert lista.remover_0146(16)
    conferir_0146(lista, "10 14")
    assert lista.remover_0146(10)
    conferir_0146(lista, "14")

    lista.inserir_fim_0146(14)         # valor repetido, remove so o primeiro
    assert lista.remover_0146(14)
    conferir_0146(lista, "14")
    lista.liberar_0146()
    conferir_0146(lista, "")


def testar_pilha_0146():
    pilha = Pilha()
    assert pilha.vazia_0146()
    deve_falhar_0146(pilha.desempilhar_0146)
    deve_falhar_0146(pilha.topo_0146)
    pilha.empilhar_0146(10)
    pilha.empilhar_0146(11)
    assert pilha.topo_0146() == 11 and pilha.tamanho_0146() == 2
    assert pilha.desempilhar_0146() == 11
    assert pilha.desempilhar_0146() == 10
    assert pilha.vazia_0146()


def testar_fila_0146():
    fila = Fila()
    deve_falhar_0146(fila.desenfileirar_0146)
    fila.enfileirar_0146(10)
    fila.enfileirar_0146(11)
    assert fila.tamanho_0146() == 2
    assert fila.desenfileirar_0146() == 10
    assert fila.desenfileirar_0146() == 11
    assert fila.vazia_0146()


def testar_deque_0146():
    deque = Deque()
    deve_falhar_0146(deque.remover_frente_0146)
    deve_falhar_0146(deque.remover_tras_0146)
    deque.inserir_frente_0146(10)
    deque.inserir_tras_0146(11)
    deque.inserir_frente_0146(14)
    conferir_0146(deque.lista, "14 10 11")
    assert deque.remover_tras_0146() == 11
    assert deque.remover_frente_0146() == 14
    assert deque.remover_tras_0146() == 10
    conferir_0146(deque.lista, "")


if __name__ == "__main__":
    testar_lista_0146()
    print("Lista Ligada: OK")
    testar_pilha_0146()
    print("Pilha: OK")
    testar_fila_0146()
    print("Fila: OK")
    testar_deque_0146()
    print("Deque: OK")
    print("Todos os testes passaram.")
