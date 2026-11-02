"""
Tenemos un grafo no dirigido que representa una grilla de n × n. Definimos que un vértice en la fila i y columna j es el vértice (i, j).
Todos los vértices tienen exactamente 4 adyacentes, salvo los de los bordes, es decir los de la primera y última fila o columna.

Implementar una función que dado el grafo y m puntos iniciales distintos en la grilla (i1 , j1 ), · · · , (im , jm ), determine si existen m
caminos disjuntos (de vértices) donde cada uno comience en un punto inicial, y termine en m puntos diferentes del borde. En los
ejemplos del dorso, el de la izquierda tiene solución (la cuál se muestra) mientras que el de la derecha no tiene solución. Utilizar
redes de flujo para resolver este problema. Indicar y justificar la complejidad del algoritmo implementado. Ejemplo en dorso de examen2025-c1-2.
"""
def caminos_disjuntos(grafo, puntos):
    red_transporte = armar_red(grafo, puntos)
    info_flujo = FordFulkerson(red_transporte, "fuente", "sumidero")

    suma_flujo = 0
    for arista, flujo in info_flujo.items():
        _, y = arista

        if y == "sumidero":
            suma_flujo += flujo

    return suma_flujo == len(puntos)

def armar_red(grafo, puntos):
    # Parto vertices en v_entrada y v_salida
    red = Grafo()

    red.agregar_vertice("fuente")
    red.agregar_vertice("sumidero")

    for v in grafo:
        red.agregar_vertice(f"{v}_entrada")

        if v in puntos:
            red.agregar_arista("fuente",f"{v}_entrada", 1)

    for v in grafo:
        red.agregar_vertice(f"{v}_salida")
        red.agregar_arista(f"{v}_entrada",f"{v}_salida", 1)

    for v in grafo:
        for w in grafo.adyacentes(v):
            red.agregar_arista(f"{v}_salida", f"{w}_entrada", 1)

    vertices_borde = obtener_sin_salida(grafo)
    for vertice in vertices_borde:
        red.agregar_arista(f"{vertice}_salida", "sumidero", 1)

    return red

def obtener_sin_salida(grafo):
    borde = set()

    for v in grafo:
        if 2 <= len(grafo.adyacentes(v)) <= 3:
            borde.add(v)

    return borde

# O(V * E) -> Por usar Ford-Fulkerson