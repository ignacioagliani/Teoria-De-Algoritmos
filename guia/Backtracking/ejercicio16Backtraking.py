from grafo import Grafo

def pintar_colectivos(colectivos:list, paradas:list[list]):
    grafo = grafizar(colectivos, paradas)
    res = pintar_colectivos_rec(grafo, 0, colectivos, {}, {v:i for i,v in enumerate(colectivos)})
    return len(set(res.values()))

def pintar_colectivos_rec(grafo, i, colectivos, asignacion_parcial, mejor_asignacion):
    cnt_colores_parcial = len(set(asignacion_parcial.values()))
    cnt_colores_mejor = len(set(mejor_asignacion.values()))

    if i == len(colectivos):
        return mejor_asignacion if cnt_colores_mejor < cnt_colores_parcial else asignacion_parcial.copy()

    if cnt_colores_parcial >= cnt_colores_mejor:
        return mejor_asignacion

    vecinos = grafo.adyacentes(colectivos[i])
    
    colores_prohibidos = {asignacion_parcial[v] for v in vecinos if v in asignacion_parcial}
    colores_totales = set(asignacion_parcial.values())
    color_nuevo = len(colores_totales)
    colores_usables = (colores_totales - colores_prohibidos) | {color_nuevo}

    for color in colores_usables:
        asignacion_parcial[colectivos[i]] = color
        mejor_asignacion = pintar_colectivos_rec(grafo, i + 1, colectivos, asignacion_parcial, mejor_asignacion)
        del asignacion_parcial[colectivos[i]]

    return mejor_asignacion

def grafizar(colectivos, paradas):
    grafo = Grafo(es_dirigido = False, vertices_init = colectivos)

    for parada in paradas:
        for colectivo1 in parada:
            for colectivo2 in parada:
                if colectivo1 != colectivo2 and not grafo.estan_unidos(colectivo1,colectivo2) and not grafo.estan_unidos(colectivo2,colectivo1):
                    grafo.agregar_arista(colectivo1, colectivo2, 1)

    return grafo
