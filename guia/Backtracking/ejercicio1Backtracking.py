from grafo.grafo import grafo as Grafo
"""
Implementar por backtracking un algoritmo que, dado un grafo no dirigido y un numero n
menor a |V|, devuelva si es posible obtener un subconjunto de n vertices tal que ningun
par de vertices sea adyacente entre si.
"""
def es_posible_subconjunto(grafo: Grafo, n: int) -> bool:

    vertices = grafo.obtener_vertices()
    seleccionados = set()

    if es_posible_subconjunto_rec(grafo,seleccionados, 0, vertices, n):
        return True

    return False

def es_posible_subconjunto_rec(grafo: Grafo, seleccionados: set, i: int, vertices: list, n: int) -> bool:
    if n == len(seleccionados):
        return True

    if i == len(grafo):
        return False

    if es_posible_subconjunto_rec(grafo, seleccionados, i + 1, vertices, n):
        return True

    for w in seleccionados:
        if vertices[i] in grafo.adyacentes(w):
            return False

    seleccionados.add(vertices[i])
    if es_posible_subconjunto_rec(grafo, seleccionados, i + 1, vertices, n):
        return True
    seleccionados.remove(vertices[i])

# Complejidad Temporal: O(2^n).
