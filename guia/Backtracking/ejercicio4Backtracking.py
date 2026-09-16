def independent_set(grafo):
    return list(independent_set_rec(grafo, set(grafo.obtener_vertices()), set(), set()))

def independent_set_rec(grafo, restantes, ind_parcial, ind_mejor):
    if len(restantes) == 0:
        return ind_mejor if len(ind_mejor) > len(ind_parcial) else ind_parcial

    if  len(ind_mejor) > len(ind_parcial) + len(restantes):
        return ind_mejor

    # si no incluto a V, recurso sobre restantes - V
    # si incluyo a V, saco vecinos y a V.
    v = seleccionar_restante(restantes)

    restantes_sin_v = restantes - {v}
    restantes_sin_v_ni_vecinos = restantes_sin_v - set(grafo.adyacentes(v))

    siv_v = independent_set_rec(grafo, restantes_sin_v, ind_parcial, ind_mejor)
    con_v = independent_set_rec(grafo, restantes_sin_v_ni_vecinos, ind_parcial | {v}, siv_v)

    return con_v

def seleccionar_restante(restantes):
    for v in restantes: return v
