from grafo import Grafo

# Regla Greedy: revisamos estado actual y filtramos en cada iteración aquellos que no pueden ser invitados porque tienen menos de cuatro conocidos.

# ¿Es Óptimo? Sí. Porque no existe ningún elementos que pudo ser invitado y que no invitemos. Solo sacamos de la lista aquellos que definitivamente no pueden ser invitados.

def invitacion(lista: list[tuple[any,any]]) -> list[any]:
    # (a, b) -> a es amigo de b
    grafo = Grafo()

    for a, b in lista:
        grafo.agregar_vertice(a)
        grafo.agregar_vertice(b)
        grafo.agregar_arista(a, b, 1)

    while True:
        borrados = []

        for v in grafo:
            if len(grafo.adyacentes(v)) < 4:
                borrados.append(v)

        if borrados == []:
            break

        for v in borrados:
            grafo.borrar_vertice(v)

    return grafo.obtener_vertices()

# Complejidad Temporal: O(V + E).