def QuickSort(arreglo: list) -> list:

    if len(arreglo) <= 1:
        return arreglo

    n = len(arreglo) // 2
    pivote = arreglo[n]
    todos_menos_pivote = arreglo[:n] + arreglo[n+1:]

    izq,der = segregar(todos_menos_pivote, pivote)

    return QuickSort(izq) + [pivote] + QuickSort(der)

def segregar(arreglo: list, pivote: any) -> list:
    izq = []
    der = []

    for elemento in arreglo:
        if elemento < pivote:
            izq.append(elemento)
        else:
            der.append(elemento)

    return izq,der

def main():
    print(QuickSort([]))
    print(QuickSort([1]))
    print(QuickSort([2,1]))
    print(QuickSort([1,2,3]))
    print(QuickSort([3,2,1]))
    print(QuickSort([7,5,8,3,9,0,5]))
    print(QuickSort([2,1,4,3,5,4]))

main()