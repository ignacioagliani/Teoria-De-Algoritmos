# Regla Greedy: voy metiendo en bolsas los elementos más chicos, hasta que no entren más
# elementos.

# ¿Es optimo? No es óptimo (es NP-Completo). Contraejemplo: con el arreglo del ejemplo,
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
