from grafo.grafo import Grafo
# Cliqué: subgrafo con todos los vertices unidos con todos
def mayor_clique(grafo: Grafo) -> Grafo:

    set_elegidos = set()
    vertices = grafo.obtener_vertices()
    mayor = _mayor_clique(grafo, vertices, 0, set_elegidos)

    return crear_clique(mayor)

def _mayor_clique(grafo: Grafo, vertices: list, i: int, set_elegidos: set) -> set:
    if i == len(grafo):
        return set_elegidos.copy()

    v = vertices[i]
    for x in set_elegidos:
        if v not in grafo.adyacentes(x):
            return _mayor_clique(grafo, vertices, i + 1, set_elegidos)
        
    set_sin_v = _mayor_clique(grafo, vertices, i + 1, set_elegidos)

    set_elegidos.add(v)
    set_con_v = _mayor_clique(grafo, vertices, i + 1, set_elegidos)
    set_elegidos.remove(v)

    return set_con_v if len(set_con_v) > len(set_sin_v) else set_sin_v

def crear_clique(verts: set):
    clique = Grafo(es_dirigido=False, vertices=list(verts))

    for v in verts:
        for w in verts:
            if v != w:
                clique.agregar_arista(v, w, 1)

    return clique

# Complejidad Temporal: O(2^n)

# 2
def maximizar_charlas(charlas: list[tuple[int, int]]):
    return _maximizar_charlas(charlas, 0, [])

def _maximizar_charlas(charlas, i, posibles_charlas: list):
    if i == len(charlas):
        return posibles_charlas.copy()

    for charla in posibles_charlas:
        if hay_interseccion_bt(charla, charlas[i]):
            return _maximizar_charlas(charlas, i + 1, posibles_charlas)

    sin_charla = _maximizar_charlas(charlas, i + 1, posibles_charlas)

    posibles_charlas.append(charlas[i])
    con_charla = _maximizar_charlas(charlas, i + 1, posibles_charlas)
    posibles_charlas.remove(charlas[i])

    return con_charla if len(con_charla) > len(sin_charla) else sin_charla

def hay_interseccion_bt(c1, c2):
    return c2[1] > c1[0] and c2[0] < c1[1]

# 3
def fes(grafo):
    cdc = componentes_debilmente_conexas(grafo, grafo.obtener_vertices())
    if cdc == [[]]:
        return 0

    return _fes(grafo, cdc, 0, 0)

def _fes(grafo, cdc, i, cnt_aristas):
    if i == len(cdc):
        return cnt_aristas

    if not tiene_ciclo(grafo, cdc[i]):
        return _fes(grafo, cdc, i + 1, cnt_aristas)

    mejor = float("inf")
    for v in cdc[i]:
        for w in grafo.adyacentes(v):
            grafo.quitar_arista(v, w)

            sin_arista = _fes(grafo, cdc, i, cnt_aristas + 1)
            mejor = min(mejor, sin_arista)
            
            grafo.agregar_arista(v, w)

    return mejor
    
def componentes_debilmente_conexas(g,v):
    pass

def tiene_ciclo(g,v):
    pass

# 4
def PathSelection(grafo, caminos: list[set]):
    return _PathSelection(grafo, caminos, [], 0)

def _PathSelection(grafo, caminos, ps, i):
    if i == len(caminos):
        return ps.copy()

    camino = caminos[i]
    for elegidos in ps:
        for v in camino:
            if v in elegidos:
                return _PathSelection(grafo, caminos, ps, i + 1)

    sin_v = _PathSelection(grafo, caminos, ps, i + 1)

    ps.append(camino)
    con_v = _PathSelection(grafo, caminos, ps, i + 1)
    ps.remove(camino)

    return con_v if len(con_v) > len(sin_v) else sin_v

"""
Resolver, utilizando backtracking, el problema de la mochila con cantidades mínimas. Este tiene el mismo planteo
al original pero además cuenta con un parámetro K, donde además de las condiciones impuestas para el problema
original, se deben utilizar al menos K elementos. Es decir, el planteo completo es: Dados n elementos de
valores v1 , v2 , ..., vn con pesos p1 , p2 , ..., pn , y valores W y K, encontrar el subconjunto de al
menos K elementos, cuya suma de valor sea máxima y cuyo peso no exceda el valor de W .
"""
def mochila_limitada(elementos: list[tuple[int, int]], W: int, K: int) -> set:
    # elementos = (valor, peso)
    if len(elementos) < K:
        return []
    return mochila_limitada_rec(elementos, W, K, 0, set(), set())

def mochila_limitada_rec(elementos: list, W: int, K: int, i: int, parcial: set, mejor: set) -> set:
    if i == len(elementos):
        if valor(parcial) > valor(mejor) and len(parcial) >= K: return parcial.copy()
        return mejor

    if valor(parcial) + valor_restantes(elementos, i) < valor(mejor):
        return mejor

    if len(parcial) + len(elementos) - i < K:
        return mejor

    if elementos[i][1] > W - peso(parcial):
        return mochila_limitada_rec(elementos, W, K, i + 1, parcial, mejor)

    sin_elemento = mochila_limitada_rec(elementos, W, K, i + 1, parcial, mejor)
    parcial.add(elementos[i])
    con_elementos = mochila_limitada_rec(elementos, W, K, i + 1, parcial, sin_elemento)
    parcial.remove(elementos[i])

    return con_elementos

def valor(conjunto):
    v = 0

    for elemento in conjunto:
        v += elemento[0]

    return v

def peso(conjunto):
    p = 0

    for elemento in conjunto:
        p += elemento[1]

    return p

def valor_restantes(elementos, i):
    v = 0
    for j in range(i, len(elementos)):
        v += elementos[j][0]
    return v

if __name__ == "__main__":
    grafo = Grafo(es_dirigido=False)
    grafo.agregar_vertice(0)
    grafo.agregar_vertice(1)
    grafo.agregar_vertice(2)
    grafo.agregar_vertice(3)
    grafo.agregar_vertice(4)
    grafo.agregar_vertice(5)

    grafo.agregar_arista(0, 1, 1)
    grafo.agregar_arista(0, 2, 1)
    grafo.agregar_arista(0, 3, 1)
    grafo.agregar_arista(0, 4, 1)
    grafo.agregar_arista(1, 2, 1)
    grafo.agregar_arista(1, 3, 1)
    grafo.agregar_arista(1, 4, 1)
    grafo.agregar_arista(2, 3, 1)
    grafo.agregar_arista(2, 4, 1)
    grafo.agregar_arista(3, 4, 1)

    print(mayor_clique(grafo).obtener_vertices())