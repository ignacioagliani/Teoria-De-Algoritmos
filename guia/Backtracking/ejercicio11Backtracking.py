"""
Escribir un algoritmo que, utilizando backtracking, dada una lista de enteros positivos L y
un entero n devuelva todos los subconjuntos de L que suman exactamente n.
"""

# Complejidad Temporal:O(2^n)

def subconjuntos_suman_L(L: list[int], n: int) -> list[list[int]]:
    objetivo, resultado_parcial, resultado, lista,idx = n, [], [], L, 0
    subconjuntos_suman_L_rec(objetivo, resultado_parcial, resultado, lista,idx)
    return resultado

def subconjuntos_suman_L_rec(objetivo, resultado_parcial, resultado, lista,idx):
    # Si ya encontre una solucion, la devuelvo y termino.
    if sum(resultado_parcial) == objetivo:
        resultado.append(resultado_parcial[:])
        return

    # Avanzo si puedo
    if sum(resultado_parcial) > objetivo or idx == len(lista):
        return

    # Pruebo si la solución parcial es válida
    subconjuntos_suman_L_rec(objetivo, resultado_parcial, resultado, lista, idx+1)

    if sum(resultado_parcial) + lista[idx] > objetivo: return

    resultado_parcial.append(lista[idx])
    subconjuntos_suman_L_rec(objetivo, resultado_parcial, resultado, lista, idx+1)
    resultado_parcial.pop()
    


if __name__ == "__main__":
    print(subconjuntos_suman_L([1,2,4,6,7,5,3,8,9], 12))