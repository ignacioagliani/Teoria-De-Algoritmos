"""
Escribir un algoritmo que, utilizando backtracking, dada una lista de enteros positivos L y
un entero n devuelva todos los subconjuntos de L que suman exactamente n.
"""

# Complejidad Temporal:O(2^n)

def subconjuntos_suman_L(L: list[int], n: int) -> list[list[int]]:
    resultado = []
    subconjuntos_suman_L_rec(n, [], resultado, L, 0)
    return resultado

def subconjuntos_suman_L_rec(objetivo, resultado_parcial, resultado, lista,idx):
    # Si ya encontre una solucion, la agrego y termino.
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

"""
Creamos lista con resultado, llamamos a la función recursiva en la función
wrapper y devolvemos resultado.

Casos de poda:

    - Si la suma parcial actual es igual al objetivo, agregamos una copia de la suma
      parcial al resultado y hacemos return.
    - Indice igual al largo de la lista (nos fuimos al choto).
    - Suma parcial supera al objetivo.

Llamamos recursivamente. Luego, si la suma parcial mas el elemento en la posicion
del indice supera el objetivo, return.

Agregamos elemento actual de la lista a la suma parcial, llamamos recursivamente y hacemos backtrack.
"""

if __name__ == "__main__":
    print(subconjuntos_suman_L([1,2,4,6,7,5,3,8,9], 12))