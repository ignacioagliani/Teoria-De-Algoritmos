"""
Las bolsas de un supermercado se cobran por separado y soportan hasta un peso máximo P, por
encima del cual se rompen. Implementar un algoritmo greedy que, teniendo una lista de pesos
de n productos comprados, encuentre la mejor forma de distribuir los productos en la menor
cantidad posible de bolsas. Realizar el seguimiento del algoritmo propuesto para bolsas con
peso máximo 5 y para una lista con los pesos: [ 4, 2, 1, 3, 5 ]. ¿El algoritmo implementado
encuentra siempre la solución óptima? Justificar. Indicar y justificar la complejidad del
algoritmo implementado.
"""

# Regla Greedy: voy metiendo en bolsas los elementos más chicos, hasta que no entren más
# elementos.

# ¿Es optimo? No es óptimo. Contraejemplo: con el arreglo del ejemplo,
# debería dar [[2, 3], [4, 1], [5]].

# Complejidad Temporal: O(n log n) por ordenamiento.

PESO_MAX = 5

def minimizar_bolsas(lista_pesos: list[int]) -> list[list[int]]:
    pesos_ordenados = sorted(lista_pesos)
    lista_bolsas = []
    bolsa = []
    suma_pesos = 0
    i = 0

    while i < len(lista_pesos):
        if pesos_ordenados[i] + suma_pesos <= PESO_MAX:
            bolsa.append(pesos_ordenados[i])
            suma_pesos += pesos_ordenados[i]
        else:
            suma_pesos = pesos_ordenados[i]
            lista_bolsas.append(bolsa)
            bolsa = [pesos_ordenados[i]]
        i += 1

    if bolsa != []: lista_bolsas.append(bolsa)
    return lista_bolsas

def main():
    print(minimizar_bolsas([ 4, 2, 1, 3, 5 ]))

main()
