from grafo import Grafo

def vertex_cover_min(grafo):
    ar = obtener_aristas(grafo)
    return list(vertex_cover_min_rec(grafo, set(), ar, set(grafo.obtener_vertices())))

def vertex_cover_min_rec(grafo, cover_actual, ar_restantes, mejor_cover):
    # Podas
    if len(ar_restantes) == 0:
        if len(cover_actual) < len(mejor_cover):
            return cover_actual
        return mejor_cover

    if len(cover_actual) >= len(mejor_cover):
        return mejor_cover

    if len(cover_actual) + cota_inferior(ar_restantes) >= len(mejor_cover):
        return mejor_cover


    u, v = seleccionar_arista(ar_restantes)

    aristas_sin_u = sacar_aristas_con(u, ar_restantes)
    aristas_sin_v = sacar_aristas_con(v, ar_restantes)

    vert_cov_con_u = vertex_cover_min_rec(grafo, cover_actual | {u}, aristas_sin_u, mejor_cover)
    vert_cov_con_v = vertex_cover_min_rec(grafo, cover_actual | {v}, aristas_sin_v, vert_cov_con_u)

    return vert_cov_con_v

def obtener_aristas(grafo):
    aristas = set()

    for v in grafo:
        for w in grafo.adyacentes(v):
            if (v,w) in aristas or (w,v) in aristas:
                continue
            aristas.add((v, w))

    return aristas

def cota_inferior(ar_restantes):
    v_usados = set()
    min_ars_a_usar = 0

    for u, v in ar_restantes:
        if u not in v_usados and v not in v_usados:
            v_usados.add(u)
            v_usados.add(v)
            min_ars_a_usar += 1

    return min_ars_a_usar

def seleccionar_arista(ar_restantes):
    for a in ar_restantes:
        return a

def sacar_aristas_con(u, ar_restantes):
    ars = set()

    for x, y in ar_restantes:
        if (u != x and u != y) and ((x, y) not in ars) and ((x, x) not in ars):
            ars.add((x, y))

    return ars
