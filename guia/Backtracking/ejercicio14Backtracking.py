def dominating_set_min(grafo):
    v = set(grafo.obtener_vertices())
    return list(dominating_set_min_rec(grafo, set(), v, v))

def dominating_set_min_rec(grafo, ds_actual, v_sin_dominar, ds_menor):
    if len(v_sin_dominar) == 0:
        return ds_actual.copy() if len(ds_actual) < len(ds_menor) else ds_menor

    if len(ds_actual) >= len(ds_menor):
        return ds_menor

    v = obtener_un_v(v_sin_dominar)
    candidatos = set(grafo.adyacentes(v)) | {v}

    for w in candidatos:
        vecinos_y_w = set(grafo.adyacentes(w)) | {w}
        nuevo_v_sin_dom = v_sin_dominar - vecinos_y_w

        ds_menor = dominating_set_min_rec(grafo, ds_actual | {w}, nuevo_v_sin_dom, ds_menor)

    return ds_menor


def obtener_un_v(v_sin_dominar):
    for v in v_sin_dominar:
        return v
