class NodoFila:
    def __init__(self, dado):
        self.dado = dado
        self.proximo = None

class Fila:
    def __init__(self):
        self.inicio = None
        self.fim = None
        self._tamanho = 0

    def enqueue(self, item):
        novo = NodoFila(item)
        if self.esta_vazia():
            self.inicio = self.fim = novo
        else:
            self.fim.proximo = novo
            self.fim = novo
        self._tamanho += 1

    def dequeue(self):
        if self.esta_vazia():
            return None
        dado = self.inicio.dado
        self.inicio = self.inicio.proximo
        if self.inicio is None:
            self.fim = None
        self._tamanho -= 1
        return dado

    def esta_vazia(self):
        return self.inicio is None

    def tamanho(self):
        return self._tamanho