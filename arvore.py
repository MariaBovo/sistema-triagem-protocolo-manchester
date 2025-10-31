class NodoArvore:
    def __init__(self, pergunta=None, cor=None):
        self.pergunta = pergunta
        self.cor = cor
        self.sim = None
        self.nao = None

    def eh_folha(self):
        return self.cor is not None


class Arvore:
    def __init__(self):
        self.raiz = self._construir_arvore()

    def _construir_arvore(self):
        vermelho = NodoArvore(cor="Vermelho")
        laranja = NodoArvore(cor="Laranja")
        amarelo = NodoArvore(cor="Amarelo")
        verde = NodoArvore(cor="Verde")
        azul = NodoArvore(cor="Azul")

        sintomas_leves = NodoArvore(pergunta="Apresenta sintomas leves (febre baixa, tosse)?")
        sintomas_leves.sim = verde
        sintomas_leves.nao = azul

        dor_intensa = NodoArvore(pergunta="Está com dor intensa?")
        dor_intensa.sim = amarelo
        dor_intensa.nao = sintomas_leves

        consciente = NodoArvore(pergunta="Está consciente?")
        consciente.nao = laranja
        consciente.sim = dor_intensa

        raiz = NodoArvore(pergunta="O paciente está respirando?")
        raiz.nao = vermelho
        raiz.sim = consciente

        return raiz

    def fazer_triagem(self):
        nodo = self.raiz

        while not nodo.eh_folha():
            resposta = input(f"{nodo.pergunta} (s/n): ").strip().lower()

            while resposta not in ['s', 'n']:
                print("Resposta inválida. Digite 's' para sim ou 'n' para não.")
                resposta = input(f"{nodo.pergunta} (s/n): ").strip().lower()

            nodo = nodo.sim if resposta == 's' else nodo.nao

        return nodo.cor