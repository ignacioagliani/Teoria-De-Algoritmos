# Regla: no puede estar dos días seguidos sin trabajar.
# Puede elegir trabajar un día, o no trabajar.
# Devolver minimo esfuerzo
# T N T T N T

# 'x' -> Esfuerzo hasta el dia x.
#                                         * x + Opt(x - 1)
#                                       /
# Ecuación de Recurrencia: Opt(x) = min
#                                       \
#                                         **x-1 + Opt(x - 2)

# * : trabajo hoy, pero no estoy forzado a trabajar ayer.
# **: no trabajo hoy, pero tengo que haber trabajado ayer.

def patricio_mas_vago(esfuerzos: list[int]) -> list[int]:
    reconstruido = []

    if len(esfuerzos) == 1: return reconstruir([0], reconstruido, 0, [0])
    if len(esfuerzos) == 2: return reconstruir([0], min(esfuerzos[0],esfuerzos[1], reconstruido, 1, [0, min(esfuerzos[0],esfuerzos[1])]))

    minimo_esfuerzo = [0 for _ in range(len(esfuerzos))]
    minimo_esfuerzo[1] = min(esfuerzos[0], esfuerzos[1])
    for i in range(2, len(esfuerzos)):
        minimo_esfuerzo[i] = min(esfuerzos[i] + minimo_esfuerzo[i - 1], esfuerzos[i - 1] + minimo_esfuerzo[i - 2])

    return reconstruir(esfuerzos, reconstruido, len(esfuerzos) - 1, minimo_esfuerzo)

def reconstruir(esfuerzos: list[int], reconstruido: list[int], i: int, opt: list[int]) -> list[int]:
    if i == 0:
        return reconstruido

    if esfuerzos[i] + opt[i - 1] < esfuerzos[i - 1] + opt[i - 2]:
        reconstruido.insert(0, esfuerzos[i])
        return reconstruir(esfuerzos, reconstruido, i - 1, opt)

    reconstruido.insert(0, esfuerzos[i - 1])
    return reconstruir(esfuerzos, reconstruido, i - 2, opt)

# 2 Falta
# v: "vertice actual"; i: "cantidad aristas".
# C. Base: s == t: return 0 else infinito
# Opt(v, i) = min( peso(u, v) + Opt(u, i - 1) )   para todo vecino u de v
def costo_cam_min(grafo, s, t, k):
    if k == 0:
        return 0 if s == t else float("inf")

    v_idx = {v: i for i, v in enumerate(grafo)}
    opt = [[float("inf") for _ in range(len(grafo) + 1)] for _ in range(k + 1)]
    opt[v_idx[s]][0] = 0
    for i in range(1, k + 1):
        for v in grafo:
            for u in grafo.adyacentes(v):
                opt[v_idx[v]][i] = min(grafo.peso_arista(u,v) + opt[v_idx[u]][i - 1], opt[v_idx[v]][i])

    return reconstruir_cam(grafo, opt, s, t, [])

def reconstruir_cam(grafo, opt, s, t, camino, k):
    if k < 0:
        camino.insert(0, s)
        return camino

    camino.insert(0, t)
    v_min = None
    d_min = float("inf")

    for w in grafo.adyacentes(t):
        if grafo.peso_arista(t, w) < d_min:
            v_min = w
            d_min = grafo.peso_arista(t, w)

    return reconstruir_cam(opt, s, v_min, camino, k - 1)

# 3
# (valor, precio, peso)
# i: indice de roducto; w: peso; A: precio
# Recurrencia: OPT(i, w, p) = max(v_i + OPT(i - 1, w - w_i, p - p_i), OPT(i - 1, w, p) ), si w >= w_i

def laura(W: int, P: int, productos: list[tuple[int, int, int]]):
    opt = [[[0 for _ in range(P + 1)] for _ in range(W + 1)] for _ in range(len(productos) + 1)]

    for i in range(1, len(productos) + 1):
        for w in range(1, W + 1):
            for p in range(1, P + 1):
                
                vi, pi, wi = productos[i - 1]
                if w >= wi and p >= pi:
                    opt[i][w][p] = max(vi + opt[i - 1][w - wi][p - pi], opt[i - 1][w][p])
                else:
                    opt[i][w][p] = opt[i - 1][w][p]

    return reconstruir_laura(opt, [], productos, len(productos), W, P)

def reconstruir_laura(opt, compras, productos, i, w, p):
    if i == 0:
        return compras

    if opt[i][w][p] > opt[i - 1][w][p]:
        _, pi, wi = productos[i - 1]
        compras.append(productos[i - 1])
        return reconstruir_laura(opt, compras, productos, i - 1, w - wi, p - pi)

    return reconstruir_laura(opt, compras, productos, i - 1, w, p)

"""
Siendo 'n' la cantidad de productos posibles a aquirir, 'p' el presupuesto máximo y 'w' el peso máximo:

Complejidad Temporal de la Reconstrucción: O(n). Se recorren los 'n' posibles
elementos, haciendo operaciones O(1) en cada llamada recursiva para elegir
cual es el producto correcto.

Complejidad de 'laura': crear la matriz 'opt' es O(n * p * w) y llenarla también lo es,
ya que se realiza una cantidad n * p * w operaciones O(1). Además, llamar devolver la
reconstrucción es O(n).

El problema es que es un algortimo pseudo-polinomial. Si 'p' y 'w' crecen un poco, el
algoritmo se vuelve mucho más lento, resultando en una complejidad exponencial.
"""

# Recurrencia:
# 'i' indice vertice.
# OPT(i) = max(v_i + OPT(i - 2), OPT(i - 1))
def ind_set_max_sum(camino, ini):
    if len(camino) == 0: return set()
    if len(camino) == 1: return set([ini])
    if len(camino) == 2: return set([max(ini, camino.adyacentes(ini)[0])])

    opt = [0 for _ in range(len(camino))]
    i = 1
    dicc_indice_vert = {0: ini}
    while i < len(camino):
        dicc_indice_vert[i] = camino.adyacentes(dicc_indice_vert[i - 1])[0]
        i += 1

    opt[0], opt[1] = ini, max(ini, dicc_indice_vert[1])
    i = 2
    v = dicc_indice_vert[i]
    while i < len(camino) - 1:
        opt[i] = max(v + opt[i - 2], opt[i - 1])
        v = dicc_indice_vert[i + 1]
        i += 1
    opt[i] = max(v + opt[i - 2], opt[i - 1])

    return reconstruir_ind_set_sum(opt, dicc_indice_vert, set(), i)

def reconstruir_ind_set_sum(opt, v, mayor_sum, i):
    if i == 0:
        mayor_sum.add(v[0])
        return mayor_sum

    elif i == 1:
        if opt[1] == v[1]:
            mayor_sum.add(v[1])
        else:
            mayor_sum.add(v[0])
        return mayor_sum

    elif i - 2 >= 0 and v[i] + opt[i - 2] > opt[i - 1]:
        mayor_sum.add(v[i])
        return reconstruir_ind_set_sum(opt, v, mayor_sum, i - 2)

    return reconstruir_ind_set_sum(opt, v, mayor_sum, i - 1)

# 'i' una posicion; 'j' .
# Recurrencia: OPT(i) = min(OPT(j) + 1) si i < j & j + arr[j] >= i
# OPT(0) = 0

"""
OPT[i]: cantidad minima de pasos para llegar a i.
j + lista[j] >= i -> 
"""
def pasos(lista: list[int]) -> int:
    opt = [float("inf") for _ in range(len(lista))]
    opt[0] = 0

    i = 1
    while i < len(lista):
        menor_cant_pasos = float("inf")
        for j in range(0, i):
            if i <= j + lista[j]:
                menor_cant_pasos = min(menor_cant_pasos, 1 + opt[j])

        opt[i] = menor_cant_pasos
        i += 1

    return opt[-1]

# i = len(lista)
def reconstruir_pasos(opt, lista, i, camino):
    for j in range(i):
        if i <= j + lista[j] and opt[i] == opt[j] + 1:
            camino.insert(0, j)
            return reconstruir_pasos(opt, lista, j, camino)
        
    return camino

def dom_set_suma_minima(grafo):
    # Caso A=0: vertice i está en el DS
    # Caso B=1: vertice i está cubierto.
    # Caso C=2: vertice i no está cubierto.

    # OPT[i][j] = V_i + min(OPT[i - 1][A], OPT[i - 1][B], OPT[i - 1][C])
    # Caso Base: OPT[0] = (Vi, +inf, 0)
    # En el caso B, si hay 0 vertices, no puede estar cuvbierto por i-1

    opt = [[0, 0, 0] for _ in range(len(grafo))]
    v = vertices_orden(grafo)
    opt[0] = [v[0], float("inf"), 0]

    for i in range(1, len(v)):
        opt[i][0] = v[i] + min(opt[i - 1][0], opt[i - 1][1], opt[i - 1][2])
        opt[i][1] = opt[i - 1][0]
        opt[i][2] = min(opt[i - 1][0], opt[i - 1][1])

    return reconstruir(opt, v)

def reconstruir(opt, v):
    ds, i, estado = [], 0, 0 if opt[-1][0] < opt[-1][1] else 1

    while i >= 0:
        if estado == 0:
            ds.append(opt[i - 1][0])
            if i > 0:
                candidatos = [opt[i - 1][0], opt[i - 1][1], opt[i - 1][2]]
                i = candidatos.index(min(candidatos))

        elif estado == 1:
            estado = 0

        else:
            candidatos = [opt[i - 1][0], opt[i - 1][1]]
            i = candidatos.index(min(candidatos))
            

        i -= 1
    
def vertices_orden(grafo):
    grados_entrada = {v: 0 for v in grafo}
    for v in grafo:
        for w in grafo.adyacentes(v):
            grados_entrada[w] += 1

    v_actual = None
    for v, gr in grados_entrada.items():
        if gr == 0:
            v_actual = v
            break

    lista = []
    while True:
        v_actual.append(v_actual)

        adyacente = grafo.adyacentes(v_actual)
        if len(adyacente) == 0:
            break
        v_actual = adyacente[0]

    return lista


if __name__ == "__main__":
    esf = [1,2,3,2,4,1,2,0,1,6,0,2,1]
    menos_esf = patricio_mas_vago(esf)
    print(menos_esf)
