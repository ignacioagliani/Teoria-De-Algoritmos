# devolver una lista de faros. Cada faro debe ser una tupla con su posición en (x,y)
# matriz booleana, indica True en las posiciones con submarinos
def submarinos(matriz):
    return list(submarinos_rec(matriz, 0, 0, set(), todas_las_celdas(matriz)))

def submarinos_rec(matriz, i, j, parcial, mejor):
    if i == len(matriz):
        if not es_valido(matriz, parcial):
            return mejor
        return mejor if len(mejor) < len(parcial) else parcial.copy()

    if len(parcial) >= len(mejor):
        return mejor

    x, y = siguiente_celda(matriz, i, j)
    
    if not cubre_submarinos(matriz, i, j):
        return submarinos_rec(matriz, x, y, parcial, mejor)

    no_incluyo_celda = submarinos_rec(matriz, x, y, parcial, mejor)
    incluyo = submarinos_rec(matriz, x, y, parcial | {(i, j)}, no_incluyo_celda)
    return incluyo

def siguiente_celda(matriz, i, j) -> tuple[int, int]:
    if i == len(matriz):
            return float("inf"), float("inf")
    elif j == len(matriz[0]):
            return i + 1,0
    else:
        return i, j + 1

def cubre_submarinos(matriz, i, j) -> bool:
    for x in range(max(0, i - 2), min(len(matriz), i + 3)):
        for y in range(max(0, j - 2), min(len(matriz[0]), j + 3)):
            if matriz[x][y] == True:
                return True
    return False

def todas_las_celdas_con_submarimo(matriz):
    celdas = set()

    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == True: celdas.add((i, j))

    return celdas

def es_valido(matriz, parcial):
    faros_cubiertos = set()
    faros_totales = 0

    for i in range(len(matriz)):
        for j in range(len(matriz[i])):
            if matriz[i][j] == True:
                faros_totales += 1

    for v in parcial:
        i, j = v
        for x in range(max(0, i - 2), min(len(matriz), i + 3)):
            for y in range(max(0, j - 2), min(len(matriz[0]), j + 3)):
                if matriz[x][y] == True:
                    faros_cubiertos.add((x, y))

    return faros_totales == len(faros_cubiertos)
