"""
Una ruta tiene un conjunto de bifurcaciones para acceder a diferentes pueblos. El listado
(ordenado por nombre del pueblo) contiene el número de kilómetro donde está ubicada cada una.
Se desea ubicar la menor cantidad de patrullas policiales (en las bifurcaciones) de tal forma
que no haya bifurcaciones con vigilancia a más de 50 km. Justificar que la solución es óptima.
Indicar y justificar la complejidad del algoritmo implementado. Ejemplo:

Ciudad 	Bifurcación
Castelli 	185
Gral Guido 	242
Lezama 	    156
Maipú 	    270
Sevigne 	194

Si pongo un patrullero en la bifurcación de Lezama, cubro Castelli y Sevigne. Pero no Gral Guido
y Maipú. Necesitaría en ese caso, poner otro. Agrego otro patrullero en Gral Guido. Con eso
tengo 2 móviles policiales en bifurcaciones que cubren todas los accesos a todas las ciudades
con distancia menor a 50km.

En un caso alternativo donde solamente se consideren las bifurcaciones de Castelli, Gral Guido
y Sevigne, la única solución óptima sería colocar un móvil policial en Sevigne.
"""

# Regla Greedy: ordeno lista por km de menor a mayor. Pongo una patrulla en la
# bifurcación más lejana del primer pueblo de la lista ordenada, pero que siga
# abarcandoló.

# ¿Es Óptimo? Sí, no se por qué.

def poner_patrullero(lista_bifurcaciones: list[tuple[str, int]]) -> list[str]:
    lista_ordenado = sorted(lista_bifurcaciones, key=lambda x: x[1])
    cuidades_con_patrullero = []
    i = 0
    cnt_pueblos = len(lista_ordenado)

    while i < cnt_pueblos:
        patrullero = i
        while patrullero + 1 < cnt_pueblos and lista_ordenado[patrullero + 1][1] - lista_ordenado[i][1] <= 50:
            patrullero += 1

        cuidades_con_patrullero.append(lista_ordenado[patrullero][0])
        km_patrullero = lista_ordenado[patrullero][1]
        i = patrullero + 1
        
        while i < cnt_pueblos and lista_ordenado[i][1] - km_patrullero <= 50:
            i += 1

    return cuidades_con_patrullero

    # Complejidad Temporal: O(n log n) por ordenamiento.

def main():
    l = [("Castelli", 185), ("Gral Guido", 242), ("Lezama", 156), ("Maipú", 270), ("Sevigne", 194)]
    print(poner_patrullero(l))

main()