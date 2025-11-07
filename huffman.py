import heapq
from collections import Counter

class NodoHuffman:
    def __init__(self, caracter=None, frecuencia=0):
        self.caracter = caracter
        self.frecuencia = frecuencia
        self.izq = None
        self.der = None

    # comparación para usar en heapq
    def __lt__(self, otro):
        return self.frecuencia < otro.frecuencia


def construir_arbol_huffman(texto):
    """Construye el árbol de Huffman a partir de un texto."""
    if not texto:
        return None

    frecuencia = Counter(texto)
    heap = [NodoHuffman(c, f) for c, f in frecuencia.items()]
    heapq.heapify(heap)

    while len(heap) > 1:
        nodo1 = heapq.heappop(heap)
        nodo2 = heapq.heappop(heap)
        nuevo = NodoHuffman(frecuencia=nodo1.frecuencia + nodo2.frecuencia)
        nuevo.izq = nodo1
        nuevo.der = nodo2
        heapq.heappush(heap, nuevo)

    return heap[0]  # raíz del árbol


def generar_codigos(nodo, prefijo="", codigos=None):
    """Genera los códigos binarios para cada carácter."""
    if codigos is None:
        codigos = {}
    if nodo is None:
        return codigos

    if nodo.caracter is not None:
        codigos[nodo.caracter] = prefijo
    else:
        generar_codigos(nodo.izq, prefijo + "0", codigos)
        generar_codigos(nodo.der, prefijo + "1", codigos)

    return codigos


def huffman_codificar(texto):
    """Codifica un texto usando el algoritmo de Huffman."""
    if not texto:
        return "", {}

    arbol = construir_arbol_huffman(texto)
    codigos = generar_codigos(arbol)
    texto_codificado = "".join(codigos[c] for c in texto)
    return texto_codificado, codigos


def huffman_decodificar(texto_codificado, codigos):
    """Decodifica un texto binario usando los códigos de Huffman."""
    if not texto_codificado or not codigos:
        return ""

    inverso = {v: k for k, v in codigos.items()}
    actual = ""
    resultado = ""

    for bit in texto_codificado:
        actual += bit
        if actual in inverso:
            resultado += inverso[actual]
            actual = ""
    return resultado
