from grafo.grafo import Grafo
"""
Implementar un algoritmo que reciba un grafo y un número n que,
utilizando backtracking, indique si es posible pintar cada vértice
con n colores de tal forma que no hayan dos vértices adyacentes con
el mismo color.
"""
def n_coloreo(grafo: Grafo, n: int) -> bool:
    visitados = set()
    vertices = grafo.obtener_vertices()
    colores = {}

    # Aca no hace falta hacer for v in grafo, ya que da igual por que vertice arranco
    if n_coloreo_rec(grafo, n, 0, visitados, colores, vertices):
        return True

    return False

def n_coloreo_rec(grafo: Grafo, n: int, i: int, visitados: set, colores: dict, vertices: list) -> bool:

    if i == len(grafo):
        return True

    v = vertices[i]
    visitados.add(v)

    for color in range(n):
        if se_puede_pintar(grafo, colores, v, color):

            colores[v] = color
            if n_coloreo_rec(grafo, n, i+1, visitados, colores, vertices):
                return True
            del colores[v]

    visitados.remove(v)
    return False

def se_puede_pintar(grafo, colores, v, color_candidato):
    for w in grafo.adyacentes(v):
        if colores.get(w) == color_candidato:  # El get devuelve None si no tiene clave. Si
            return False                       # w no esta pintado, no crashea como colores[w]

    return True

# Complejidad Temporal: O(2^n)
