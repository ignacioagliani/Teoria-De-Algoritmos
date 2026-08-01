# Regla Greedy: ordeno lista por km de menor a mayor. Pongo una patrulla en la
# bifurcación más lejana del primer pueblo de la lista ordenada, pero que siga
# abarcandoló.

# ¿Es Óptimo? Sí, no se por qué.

def poner_patrullero(lista_bifurcaciones: list[tuple[str, int]]) -> list[str]:
    lista_ordenado = sorted(lista_bifurcaciones, key=lambda x: x[1])
    cuidades_con_patrullero = []
    i = 0
    n = len(lista_ordenado)

    while i < len(lista_ordenado):
        patrullero = i
        while patrullero + 1 < n and lista_ordenado[patrullero + 1][1] - lista_ordenado[i][1] <= 50:
            patrullero += 1

        cuidades_con_patrullero.append(lista_ordenado[patrullero][0])
        km_patrullero = lista_ordenado[patrullero][1]
        i = patrullero + 1
        
        while i < n and lista_ordenado[i][1] - km_patrullero <= 50:
            i += 1

    return cuidades_con_patrullero

    # Complejidad Temporal: O(n log n) por ordenamiento.

def main():
    l = [("Castelli", 185), ("Gral Guido", 242), ("Lezama", 156), ("Maipú", 270), ("Sevigne", 194)]
    print(poner_patrullero(l))

main()