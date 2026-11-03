from collections import deque as Cola

def FordFulkerson(red, s, t) -> dict:
    # Diccionario {(arista): flujo}
    red_residual = red.copy()
    dicc_arista_flujo = {}

    for v in red:
        for w in red.adyacentes(v):
            dicc_arista_flujo[(v, w)] = 0

    while True:
        caminos_fuente, menor_flujo, anteriores = bfs(red_residual, s, t)
        if t not in caminos_fuente:
            break

        actual = t
        while actual != s:
            if red.estan_unidas(anteriores[actual], actual):
                dicc_arista_flujo[(anteriores[actual], actual)] += menor_flujo
            else:
                dicc_arista_flujo[(actual, anteriores[actual])] -= menor_flujo

            actualizar_grafo_residual(red_residual, anteriores[actual], actual, menor_flujo)
            actual = anteriores[actual]

    return dicc_arista_flujo

def bfs(grafo, s, t):
    cola = Cola()
    visitados = set()
    menor_flujo = float("inf")
    anterior = {}
    camino = []

    cola.append(s)
    visitados.add(s)
    camino.append(s)
    anterior[s] = None

    while len(cola) != 0:
        v = cola.popleft()

        for w in grafo.adyacentes(v):
            if w in visitados: continue
            anterior[w] = v
            cola.append(w)
            visitados.add(w)
            camino.append(w)

    if t not in camino:
        return camino, menor_flujo, anterior

    actual = t
    while actual != s:
        if menor_flujo > grafo.peso_arista(anterior[actual], actual): menor_flujo = grafo.peso_arista(anterior[actual], actual)
        actual = anterior[actual]

    return camino, menor_flujo, anterior

def actualizar_grafo_residual(grafo_residual, u, v, valor):
    flujo_u_v = grafo_residual.peso_arista(u, v)
    grafo_residual.borrar_arista(u, v)
    grafo_residual.agregar_arista(u, v, flujo_u_v - valor)

    if grafo_residual.peso_arista(u, v) == 0:
        grafo_residual.borrar_arista(u, v)
    
    if not grafo_residual.estan_unidas(v, u):
        grafo_residual.agregar_arista(v, u, valor)

    else:
        flujo_v_u = grafo_residual.peso_arista(v, u)
        grafo_residual.borrar_arista(v, u)
        grafo_residual.agregar_arista(v, u, flujo_v_u + valor)
