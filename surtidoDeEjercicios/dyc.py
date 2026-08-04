"""
Implementar un algoritmo de división y conquista que reciba un arreglo de K arreglos/listas ordenadas, cada una de H elementos
(es decir, en total hay n = K*H elementos) y devuelva un arreglo con todos los elementos, ya ordenados. El algoritmo debe utilizar la
información del enunciado para considerarse aprobable. NO utilizar un heap para resolver el problema, se está evaluando división y
conquista.
Una vez implementado, puede que no sea posible utilizar el Teorema Maestro para calcular su complejidad. Explicar por qué es el caso.
Dar cuál sería la complejidad con una breve justificación (no es necesario hacer una demostración). En caso que tu implementación sí
permita calcular su complejidad con el Teorema Maestro, recomendamos revisar que esté bien hecho y, si lo está, dar su complejidad
dada por el teorema.
"""
def ordenar(lista):
    if len(lista) == 1:
        return lista[0]

    n = len(lista) // 2
    izq = ordenar(lista[:n])
    der = ordenar(lista[n:])

    return merge(izq, der)

def merge(lista1, lista2):
    ordenado = []
    i, j = 0, 0

    while i < len(lista1) and j < len(lista2):
        if lista1[i] < lista2[j]:
            ordenado.append(lista1[i])
            i += 1
        else:
            ordenado.append(lista2[j])
            j += 1

    ordenado.extend(lista1[i:])
    ordenado.extend(lista2[j:])

    return ordenado

# Complejidad Temporal O(n log k).

def main():
    lista_arreglos = [[5,6,9],[1,2,3],[4,7,8],[10, 11, 12], [3,3,3]]
    print(ordenar(lista_arreglos))

main()