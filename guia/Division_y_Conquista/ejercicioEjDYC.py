"""
Dado un arreglo de n enteros (no olvidar que pueden haber números negativos), encontrar el subarreglo contiguo de máxima suma, utilizando División y Conquista. Indicar y justificar la complejidad del algoritmo. Ejemplos:

    [5, 3, 2, 4, -1] →  [5, 3, 2, 4]
    [5, 3, -5, 4, -1] →  [5, 3]
    [5, -4, 2, 4, -1] → [5, -4, 2, 4]
    [5, -4, 2, 4] → [5, -4, 2, 4]
"""

def subarreglo_suma_max(arreglo: list[int]) -> list[int]:
    if len(arreglo) == 0 or len(arreglo) == 1: return arreglo

    return subarreglo_suma_max_rec(arreglo, 0, len(arreglo) - 1)

def subarreglo_suma_max_rec(arr: list[int], ini: int, fin: int) -> list[int]:
    if fin == ini:
        # len = 1
        return [arr[ini]]

    medio = (ini + fin) // 2
    max_izq = subarreglo_suma_max_rec(arr, ini, medio)
    max_der = subarreglo_suma_max_rec(arr, medio + 1, fin)
    max_mid = suma_max_medio(arr, ini, medio, fin)

    return mayor_subarreglo(max_izq, max_mid, max_der)

def suma_max_medio(arr: list[int], ini: int, medio: int, fin: int) -> list[int]:
    suma_izq = -float("inf")
    acumulado = 0
    ini_mid = medio

    for i in range(medio, ini - 1, -1):
        acumulado += arr[i]
        if acumulado > suma_izq:
            suma_izq = acumulado
            ini_mid = i

    suma_der = -float("inf")
    acumulado = 0
    fin_mid = medio + 1

    for i in range(medio + 1, fin + 1):
        acumulado += arr[i]
        if acumulado > suma_der:
            suma_der = acumulado
            fin_mid = i

    return arr[ini_mid: fin_mid + 1]

def mayor_subarreglo(a1: list[int], a2: list[int], a3: list[int]) -> list[int]:
    mayor_suma = max(sum(a1), sum(a2), sum(a3))
    if sum(a1) == mayor_suma: return a1
    if sum(a2) == mayor_suma: return a2
    return a3

# Ecución de recurrencia: T(n) = 2 T(n/2) + O(n); Complejidad Temporal: O(n log n)

if __name__ == "__main__":
    arr = [7, -5, 4, 11, -2, -1] # Salida esperada: [7, -5, 4, 11]
    arr2 = [1,2,3,4,5,6,7]
    arr3 = [10,1,-8]
    print(subarreglo_suma_max(arr2))