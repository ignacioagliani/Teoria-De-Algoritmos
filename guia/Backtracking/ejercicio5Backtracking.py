from grafo.grafo import Grafo
"""
Un camino hamiltoniano, es un camino de un grafo, que visita todos los vértices del grafo una
sola vez. Implementar un algoritmo por backtracking que encuentre un camino hamiltoniano de un
grafo dado.
"""
def camino_hamiltoniano(grafo: Grafo) -> list:
    visitados = set()
    camino = []

    for v in grafo:
        if camino_hamiltoniano_rec(grafo, visitados, camino, v):
            return camino
    
    return None

def camino_hamiltoniano_rec(grafo: Grafo, visitados: set, camino: list, v) -> bool:
    camino.append(v)
    visitados.add(v)

    if len(camino) == len(grafo):
        return True

    for w in grafo.adyacentes(v):
        if w not in visitados:
            if camino_hamiltoniano_rec(grafo, visitados, camino, w):
                return True

    camino.pop()
    visitados.remove(v)
    return False

# Complejidad Temporal: O(2^n)

if __name__ == "__main__":
    g = Grafo(es_dirigido=False, vertices=[1, 2, 3, 4, 5, 6, 7])

    g.agregar_arista(1, 2, 1)
    g.agregar_arista(2, 3, 1)
    g.agregar_arista(3, 4, 1)
    g.agregar_arista(4, 5, 1)
    g.agregar_arista(5, 6, 1)
    g.agregar_arista(6, 7, 1)

    g.agregar_arista(1, 3, 1)
    g.agregar_arista(2, 4, 1)
    g.agregar_arista(3, 6, 1)
    g.agregar_arista(4, 7, 1)
    g.agregar_arista(1, 5, 1)

    print(camino_hamiltoniano(g))
