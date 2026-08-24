"""
Dados un conjunto de n elementos, y 2 arreglos de longitud n, con dichos elementos. El arreglo
A está completamente ordenado de menor a mayor. El arreglo B se encuentra desordenado.
Indicar, por división y conquista, la cantidad de inversiones necesarias al arreglo B para que
quede ordenado de menor a mayor, con un orden de complejidad mejor que O(n^2). Justificar la
complejidad del algoritmo mediante el teorema maestro.
"""
def cantidad_inversiones(arr) -> tuple[list, int]:
    if len(arr) < 2: return arr, 0

    n = len(arr) // 2
    izq, cnt_izq = cantidad_inversiones(arr[:n])
    der, cnt_der = cantidad_inversiones(arr[n:])

    ordenado, cantidad_cruzada = contar_inversiones(izq, der)

    return ordenado, cnt_izq + cantidad_cruzada + cnt_der

def contar_inversiones(izq, der):
    ordenado = []
    inversiones = 0
    i_izq = 0
    i_der = 0

    while i_izq < len(izq) and i_der < len(der):
        if izq[i_izq] > der[i_der]:
            ordenado.append(der[i_der])
            i_der += 1
            inversiones += len(izq) - i_izq

        elif der[i_der] >= izq[i_izq]:
            ordenado.append(izq[i_izq])
            i_izq += 1

    ordenado.extend(izq[i_izq:])
    ordenado.extend(der[i_der:])

    return ordenado, inversiones

# Ecuación de Recurrencia: T(n) = 2 T(n / 2) + O(n); Complejidad Temporal O(n log n).

if __name__ == "__main__":
    A = [1, 2, 7, 11]
    B = [7, 5, 1, 0]
    C = [10,9,8,7,6,5,4]
    ord, cnt = cantidad_inversiones(C)
    print(cnt)
