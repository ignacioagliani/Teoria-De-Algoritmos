"""
Implementar un algoritmo que dado un Grafo no dirigido nos devuelva un conjunto de
vértices que representen un máximo Independent Set del mismo.
"""

# ¿Que es independent set? grupo de vértices donde ningún par de ellos está conectado
# por una arista.

def max_independent_set(grafo):
    vertices = grafo.obtener_vertices()
    elegidos = set()
    return independent_set_rec(grafo, vertices, elegidos, 0) 

def independent_set_rec(grafo, vertices, elegidos, i) -> set:
    # Consultar: puedo hacer mas podas?
    if i == len(grafo):
        return elegidos.copy()

    v = vertices[i]
    for x in elegidos:
        if v in grafo.adyacentes(x):
            return independent_set_rec(grafo, vertices, elegidos, i + 1) # no considero i, pero isgo investigando

    set_sin_v = independent_set_rec(grafo, vertices, elegidos, i + 1)

    elegidos.add(v)
    set_con_v = independent_set_rec(grafo, vertices, elegidos, i + 1)
    elegidos.remove(v)

    return set_con_v if len(set_con_v) > len(set_sin_v) else set_sin_v
