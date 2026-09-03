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

if __name__ == "__main__":
    esf = [1,2,3,2,4,1,2,0,1,6,0,2,1]
    menos_esf = patricio_mas_vago(esf)
    print(menos_esf)
