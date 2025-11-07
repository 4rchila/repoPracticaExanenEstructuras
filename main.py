from huffman import huffman_codificar, huffman_decodificar
from hashFn import fnv1_hash

def main():
    texto = input("Escribe el texto que deseas comprimir")
    
    print("--MENU--")
    print("1. calcular hash del texto")
    print("2. comprimir texto")
    optMenu = int(input("Escribe el numero para empezar a trabajar con el texto"))

    if optMenu == 1:
        hash = fnv1_hash(texto)

        print(f"El hash FNV-1 del texto es: {hash}")
    
    elif optMenu == 2:
        texto_Comprimido = huffman_codificar(texto)

        tamano_original = len(texto)*8
        tamano_comprimido = len(texto_Comprimido)*8

        relacion = tamano_comprimido / tamano_original

        print(f"Tamaño original: {tamano_original} bits")
        print(f"Tamaño comprimido: {tamano_comprimido} bits")
        print(f"Tasa de compresión: {relacion:.2f}")
    
    else:
        print("Opcion invalida. Por favor vuelva a intentarlo")

