def MergeSort(arreglo: list) -> list:

    if len(arreglo) <= 1:
        return arreglo

    n = len(arreglo) // 2

    izq = MergeSort(arreglo[:n])
    der = MergeSort(arreglo[n:])

    return merge(izq, der)

def merge(izq: list, der: list) -> list:
    # PreCond: izq y der ordenados
    ordenado = []
    i = 0
    d = 0

    while i < len(izq) and d < len(der):
        if izq[i] < der[d]:
            ordenado.append(izq[i])
            i += 1
        else:
            ordenado.append(der[d])
            d += 1

    ordenado.extend(izq[i:])
    ordenado.extend(der[d:])

    return ordenado

"""
Funcionamiento: el caso base es que la lista tenga 1 o 0 elementos.
En ese caso, ya está ordenada; luego, llamamos recursivamente a
izquierda y derecha. Un truco para los ejercicios de division
y conquista es asumir que la funcion funca; en ese caso, en
'izq' est'a la mitad izquierda ordenada y en 'der' está la mitad
derecha ordenada. Entonces, lo que hacemos es juntar ambas listas
y mergearlas.

Complejidad temporal: por teorema maestro, como la ecuacion de 
recurrencia es T(n) = 2T(n/2) + O(n), la complejidad temporal es
O(n log n).
"""

def main():
    print(MergeSort([]))
    print(MergeSort([1]))
    print(MergeSort([2,1]))
    print(MergeSort([1,2,3]))
    print(MergeSort([3,2,1]))
    print(MergeSort([7,5,8,3,9,0,5]))
    print(MergeSort([2,1,4,3,5,4]))

main()
