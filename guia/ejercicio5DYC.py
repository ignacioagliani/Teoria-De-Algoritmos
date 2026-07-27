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

def main():
    print(MergeSort([]))
    print(MergeSort([1]))
    print(MergeSort([2,1]))
    print(MergeSort([1,2,3]))
    print(MergeSort([3,2,1]))
    print(MergeSort([7,5,8,3,9,0,5]))
    print(MergeSort([2,1,4,3,5,4]))

main()
