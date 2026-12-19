# mostra as sequencias da parte 2, rodar com: python main.py
# matricula final 0146, somando 10 em cada digito: 10, 11, 14 e 16
from deque_ligado import Deque
from fila import Fila
from lista_ligada import ListaLigada
from pilha import Pilha

V1, V2, V3, V4 = 10, 11, 14, 16


def mostrar_0146(operacao, estrutura):
    print("  " + operacao)
    print("      " + estrutura.texto_0146())


def mostrar_ambas_0146(operacao, pilha, fila):
    print("  " + operacao)
    print("      Pilha: " + pilha.texto_0146())
    print("      Fila:  " + fila.texto_0146())


def demonstrar_lista_0146():
    print("\n1) LISTA LIGADA")
    lista = ListaLigada()
    mostrar_0146("estado inicial", lista)
    lista.inserir_inicio_0146(V1)
    mostrar_0146("inserir_inicio(10)", lista)
    lista.inserir_fim_0146(V2)
    mostrar_0146("inserir_fim(11)", lista)
    lista.inserir_inicio_0146(V3)
    mostrar_0146("inserir_inicio(14)", lista)
    lista.inserir_fim_0146(V4)
    mostrar_0146("inserir_fim(16)", lista)
    lista.remover_0146(V1)
    mostrar_0146("remover(10)", lista)
    lista.remover_0146(V3)
    mostrar_0146("remover(14)", lista)
    lista.liberar_0146()
    mostrar_0146("liberar()", lista)


def demonstrar_pilha_fila_0146():
    print("\n2) PILHA E FILA (topo da pilha = inicio da lista)")
    pilha = Pilha()
    fila = Fila()
    mostrar_ambas_0146("estado inicial", pilha, fila)
    pilha.empilhar_0146(V1)
    mostrar_ambas_0146("empilhar(10)", pilha, fila)
    pilha.empilhar_0146(V2)
    mostrar_ambas_0146("empilhar(11)", pilha, fila)
    fila.enfileirar_0146(pilha.desempilhar_0146())
    mostrar_ambas_0146("enfileirar(desempilhar())", pilha, fila)
    pilha.empilhar_0146(V3)
    mostrar_ambas_0146("empilhar(14)", pilha, fila)
    fila.enfileirar_0146(V4)
    mostrar_ambas_0146("enfileirar(16)", pilha, fila)
    saiu = fila.desenfileirar_0146()
    mostrar_ambas_0146("desenfileirar() -> " + str(saiu), pilha, fila)
    pilha.liberar_0146()
    fila.liberar_0146()


def demonstrar_deque_0146():
    print("\n3) DEQUE")
    deque = Deque()
    mostrar_0146("estado inicial", deque)
    deque.inserir_frente_0146(V1)
    mostrar_0146("inserir_frente(10)", deque)
    deque.inserir_tras_0146(V2)
    mostrar_0146("inserir_tras(11)", deque)
    deque.inserir_frente_0146(V3)
    mostrar_0146("inserir_frente(14)", deque)
    saiu = deque.remover_tras_0146()
    mostrar_0146("remover_tras() -> " + str(saiu), deque)
    deque.inserir_tras_0146(V4)
    mostrar_0146("inserir_tras(16)", deque)
    saiu = deque.remover_frente_0146()
    mostrar_0146("remover_frente() -> " + str(saiu), deque)
    deque.liberar_0146()


if __name__ == "__main__":
    demonstrar_lista_0146()
    demonstrar_pilha_fila_0146()
    demonstrar_deque_0146()
