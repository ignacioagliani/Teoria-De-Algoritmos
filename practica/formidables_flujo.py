def FordFulkerson(grafo, s, t):
    flujo = {}

    for v in grafo:
        for w in grafo.adyacentes(v):
            flujo[(v, w)] = 0

    red = grafo.copy()

    while True:
        camino_s_t = bfs(red, s, t)

        if camino_s_t is None:
            break

        min_flujo = obtener_minimo(red, camino_s_t)

        actual = camino_s_t[0]
        for i in range(1, len(camino_s_t)):

            if grafo.estan_unidos(actual, camino_s_t[i]):
                flujo[(actual, camino_s_t[i])] += min_flujo

            else:
                flujo[(camino_s_t[i], actual)] -= min_flujo

            actualizar_grafo_residual(red, actual, camino_s_t[i], min_flujo)
            actual = camino_s_t[i]

    return flujo

def bfs(red, s, t):
    if s not in red or t not in red:
        return None

    cola = Cola()
    visitados = set()
    padres = {}

    cola.encolar(s)
    visitados.add(s)
    padres[s] = None

    sumidero_fue_registrado = False

    while len(cola) > 0:
        v = cola.desencolar()

        if v == t:
            sumidero_fue_registrado = True

        for w in red.adyacentes(v):
            if w in visitados: continue
            cola.encolar(w)
            visitados.add(w)
            padres[w] = v

    if not sumidero_fue_registrado:
        return None

    camino = []
    actual = t

    while actual != s:
        camino.append(actual)
        actual = padres[actual]

    camino.append(s)

    return camino[::-1]

def obtener_minimo(red, camino_s_t):
    minimo_flujo = float("inf")
    actual = camino_s_t[0]

    for i in range(1, len(camino_s_t)):
        if minimo_flujo > red.obtener_peso(actual, camino_s_t[i]):
            minimo_flujo = red.obtener_peso(actual, camino_s_t[i])
        actual = camino_s_t[i]

    return minimo_flujo

def actualizar_grafo_residual(red, s, t, min_flujo):
    if red.obtener_peso(s, t) == min_flujo:
        red.borrar_arista(s, t)

        if red.estan_unidas(t, s):
            peso_anti = red.obtener_peso(t, s)
            red.borrar_arista(t, s)
            red.agregar_arista(t, s, peso_anti + min_flujo)

        else:
            red.agregar_arista(t, s, min_flujo)

    else:
        peso_s_t = red.obtener_peso(s, t)
        peso_anti = None

        if red.estan_unidas(t, s):
            peso_anti = red.obtener_peso(t, s)

        red.borrar_arista(s, t)
        red.agregar_arista(s, t, peso_s_t - min_flujo)
        
        if red.estan_unidas(t, s):
            red.borrar_arista(t, s)

        if peso_anti is not None:
            red.agregar_arista(t, s, peso_anti + min_flujo)

        if not red.estan_unidas(t, s):
            red.agregar_arista(t, s, min_flujo) 

# COmplejidad: O(V * E²)

# 3 Corte Mínimo
# Fuente: arquero rival. Sumidero: arco Argentina.
# Particiono jugadores en in y out. Arquero solo en out. Arco Argentina solo in.
# Peso de aristas entre nodo_in -> nodo_out = 1; arista noto_out -> nodo_in = float("inf")
# Correr Frod-Fulkerson.
# Los jugadores a marcar son los del corte mínimo (hago bfs desde fuente y me quedo con los que,
# al hacer un bfs desde fuente, exista un nodo in en visitados y no un nodo out en visitados).
def corte_scaloni(jugadores):
    # jugador = {"j1": ["j2", "gol"], ...}
    red_transporte, nombre_jugadores = armar_grafo_scaloni(jugadores)
    info_flujo, red_residual = FordFulkerson(red_transporte, "arquero_out", "arco_in")
    return corte_minimo_verts(red_residual, nombre_jugadores)

def armar_grafo_scaloni(jugadores):
    grafo = Grafo(es_dirigido=True)

    grafo.agregar_vertice("arquero_out")
    grafo.agregar_vertice("arco_in")

    nombre_jugadores = set()

    for jugador, pases in jugadores.items():
        if jugador == "arquero":
            continue

        if jugador not in nombre_jugadores:
            nombre_jugadores.add(jugador)

            grafo.agregar_vertice(f"{jugador}_in")
            grafo.agregar_vertice(f"{jugador}_out")

            grafo.agregar_arista(f"{jugador}_in", f"{jugador}_out", 1)

        for opcion in pases:
            if opcion == "gol":
                grafo.agregar_arista(f"{jugador}_out", "arco_in", float("inf"))
            else:
                if opcion not in nombre_jugadores:
                    nombre_jugadores.add(opcion)
                    grafo.agregar_vertice(f"{opcion}_in")
                    grafo.agregar_vertice(f"{opcion}_out")
                    grafo.agregar_arista(f"{opcion}_in", f"{opcion}_out", 1)

                grafo.agregar_arista(f"{jugador}_out", f"{opcion}_in", float("inf"))

    nombre_jugadores.add("arquero")
    for pase in jugadores["arquero"]:
        grafo.agregar_arista("arquero_out", f"{pase}_in", float("inf"))

    return grafo, nombre_jugadores

def corte_minimo_verts(red_residual, nombre_jugadores):
    visitados = bfs_sin_destino(red_residual, "arquero_out")
    corte = set()

    for jugador in nombre_jugadores:
        if f"{jugador}_in" in visitados and f"{jugador}_out" not in visitados:
            corte.add(jugador)

    return corte

def bfs_sin_destino(red_residual, s):
    cola = Cola()
    visitados = set()

    cola.encolar(s)
    visitados.add(s)

    while len(cola) > 0:
        v = cola.desencolar()

        for w in red_residual.adyacentes(v):
            if w in visitados: continue

            cola.encolar(w)
            visitados.add(w)

    return visitados

"""
Complejidad: sean V los jugadores y E los pases de jugador a jugador o jugador a gol.

Armar la red de transporte es O(V + E), porque se hacen operaciones O(1), como crear un grafo, 
agregar vertices, etc. Tambien se recorren los V jugadores y los E pases para armar el grafo, 
haceindo opraciones O(1).

Debido a que los pesos de las aristas de la red no son arbitrarios, la complejidad de Ford-
Fulkerson es O(V * E).

Hallar el corte minimo es O(V + E), ya que hacer un BFS es O(V + E). A su vez, recorrer todos
los jugadores para ver quienes estan en el corte es O(V).

Finalmente,

T(V, E) = O(V + E) + O(V * E) + O(V + E) = O(V * E)

La complejidad del algoritmo es O(V * E).
"""

# 4
def custodia(lugares: set, puertas_conexiones: set, hab_joyas, zona_exterior):
    # lugares = {l1, l2, ...} (incluye zona exterior y hab_joyas); puertas_conexiones = {(l1, l2), ...}
    grafo, ficticias = armar_grafo_lunatico(lugares, puertas_conexiones)
    _, red_redisual = FordFulkerson(grafo, hab_joyas, zona_exterior)
    conj_corte = obtener_corte(grafo, red_redisual, hab_joyas, ficticias)
    return conj_corte

def armar_grafo_lunatico(lugares, puertas_conexiones):
    grafo = Grafo(es_dirigido=True, vertices_init=list(lugares))
    aristas_ficticias = {}

    for conexion in puertas_conexiones:
        v1, v2 = conexion

        if grafo.estan_unidas(v2, v1):
            e1 = (v1, f"intermedio_{v1}_{v2}")
            e2 = (f"intermedio_{v1}_{v2}", v2)

            aristas_ficticias[e1] = (v2, v1)
            aristas_ficticias[e2] = (v2, v1)

            grafo.agregar_vertice(f"intermedio_{v1}_{v2}")
            grafo.agregar_arista(e1[0], e1[1], 1)
            grafo.agregar_arista(e2[0], e2[1], 1)

        else:
            grafo.agregar_arista(v1, v2, 1)

    return grafo, aristas_ficticias

def obtener_corte(grafo, red_redisual, fuente, ficticias):
    visitados, conj_corte, corte_filtrado = bfs(red_redisual, fuente), set(), set()

    for v in grafo:
        for w in grafo.adyacentes(v):

            if v in visitados and w not in visitados:
                    conj_corte.add((v, w))

    for arista in conj_corte:
        if arista in ficticias:
            corte_filtrado.add(ficticias[arista])
        else:
            corte_filtrado.add(arista)

    return corte_filtrado

def bfs(grafo, fuente):
    cola = Cola()
    visitados = set()

    cola.encolar(fuente)
    visitados.add(fuente)

    while cola:
        v = cola.desencolar()

        for w in grafo.adyacentes(v):
            if w in visitados: continue

            cola.encolar(w)
            visitados.add(w)

    return visitados

"""
Complejidad: sean 'V' los lugares de la casa y 'E' las conexiones.
    - armar_grafo_lunatico recorre todas las conexiones, creando vertices intermedios cuando es necesario. Esto
    implica hacer E veces operaciones O(1). Luego, la función es O(E).

    - obtener_corte: recorre todos los vertices y aristas del grafo que armamos, metiendo en un set las
    aristas que queremos sacar. Todo el for cuesta O(V + E). Notar que, a pesar que el grafo tenga más 
    vertices y aristas que las dadas inicialmente por el problema, la complejidad se puede expresar con
    V y E de todas formas, ya que la cantidad de vertices y aristas va a ser una constante despreciable
    multiplicado por V (para los vertices) y una constante multiplicada por E (para las aristas).
    Además, llama a bfs, que es O(V + E).

    - bfs: recorre todas las aristas y vertices de la red residual haciendo operaciones O(1). Esto
    tiene un costo de O(V + E).

    - custodia: llama a armar_grafo_lunatico (O(E)), a FordFulkerson (O(V*E), ya que todos los pesos
    de las aristas son 1, es decir, está acotado por una constante despreciable al lado de V y E). Por
    último, llama a obtener_corte (O(V+E))

    Finalmente, la complejidad temporal de custodia es:

    T(V, E) = O(E) + O(V * E) + O(V + E) = O(V * E)
"""

# 5
def visible(interruptor, luz):
    return True

def ergonomicidad(interruptores: set, luces: dict):
    # interrupetes = {i1, ..., in}
    # luces = {l1: [i1,i4], ..., ln:[...]}
    red_transporte = armar_grafo_ergonomico(interruptores, luces)
    info_flujo = FordFulkerson(red_transporte, "superfuente", "supersumidero")
    return asignacion_ergonomica(info_flujo, interruptores)

def armar_grafo_ergonomico(interruptores, luces):
    grafo = Grafo(es_dirigido=True)

    grafo.agregar_vertice("superfuente")
    grafo.agregar_vertice("supersumidero")

    for interruptor in interruptores:
        grafo.agregar_vertice(interruptor)
        grafo.agregar_arista("superfuente", interruptor, 1)

    for luz, interruptoress in luces.items():
        grafo.agregar_vertice(luz)

        for interruptor in interruptoress:
            if visible(interruptor, luz):
                grafo.agregar_arista(interruptor, luz, 1)

        grafo.agregar_arista(luz, "supersumidero", 1)

    return grafo

def asignacion_ergonomica(info_flujo, interruptores):
    lista_asignaciones = []

    for arista, flujo in info_flujo.items():
        v, w = arista

        if v in interruptores and flujo > 0:
            lista_asignaciones.append((v, w))

    return None if len(lista_asignaciones) != len(interruptores) else lista_asignaciones

"""
Complejidad: Sea V la cantidad de interruptores (notar que len(interruptores) == len(luces)).

La complejidad de armar la red es, en el peor caso (cada luz está conectado a todos los interruptores)
O(V²).

El algoritmo de Ford-Fulkerson va a tener una complejidad de O(V * E), ya que todas las aristas
tienen capacidad 1. E = V² en el peor caso. Por lo tanto, va a tener complejidad O(V³).

Recorrer todas las aristas para armar las asignaciones es O(E), con E = V², la complejidad es O(V²)

Finalmente, 

T(V) = O(V²) + O(V³) + O(V²) = O(V³)

Como |V| = n, la complejidad final es O(n³).
"""

# 5
def disjuntos(grafo, puntos):
    red_transporte = armar_grafo_disjuntos(grafo, puntos)
    info_flujo = FordFulkerson(red_transporte, "superfuente", "supersumidero")
    return True if existe_asignacion(info_flujo, puntos) else False

def armar_grafo_disjuntos(g, puntos):
    grafo = Grafo(es_dirigido = True)

    grafo.agregar_vertice("superfuente")
    grafo.agregar_vertice("supersumidero")

    # Agrego vertices entrada/salida por cada vertice
    for v in g:
        grafo.agregar_vertice(f"{v}_in")
        grafo.agregar_vertice(f"{v}_out")

        grafo.agregar_arista(f"{v}_in", f"{v}_out", 1)

    # HAgo conexiones
    for v in g:
        for w in g.adyacentes(v):
            grafo.agregar_arista(f"{v}_out", f"{w}_in", 1)

    # Agrego arista superfuente -> puntos
    for v in puntos:
        grafo.agregar_arista("superfuente", f"{v}_in", 1)

    # Agrego arista borde -> supersumidero
    vertices_borde = obtener_borde(g)
    for v in vertices_borde:
        grafo.agregar_arista(f"{v}_out", "supersumidero", 1)

    return grafo

def obtener_borde(grafo):
    vertices = []

    for v in grafo:
        if 2 <= len(grafo.adyacentes(v)) <= 3:
            vertices.append(v)

    return vertices

def existe_asignacion(info_flujo, puntos):
    flujo_borde = 0

    for arista, flujo in info_flujo.items():
        v, w = arista

        if w == "supersumidero" and flujo > 0:
            flujo_borde += 1

    return flujo_borde == len(puntos)

"""
Complejidad: sea V la cantidad de vertices y E la cantidad de aristas en el grafo original.

Armar grafo cuesta O(V + E), ya que se recorren varias veces los vertices haciendo operaciones O(1),
lo cual es O(V) y una vez los vertices y sus adyacentes, lo cual es O(V + E).

Como el tamaño del grafo depende de la cantidad de vertices y aristas del grafo original y, ademas, 
todas las aristas del grafo nuevo tienen capacidad 1, ejecutar ford-fulkerson cuenta O(V*E).

Ver si hay asignación es O(E).

Finalmente,
T(V, E) = O(V + E) + O(V * E) + O(E) = O(V * E)

La complejidad del algoritmo es O(V * E).
"""

# 6 [Circulaciones con Demanda]
# Creo superfuente y supersumidero
# Elimino antiparalelas y bucles
# Conecto superfuente a vertices donde se cargan bolsos.
# Conecto supersumidero a vertices donde se descargan.
# Es satisfacible si demanda_total == flujo_maximo
def hollander(grafo):
    red_transporte = armar_grafo_hollander(grafo)
    info_flujo = FordFulkerson(red_transporte, "superfuente", "supersumidero")
    return demanda_total(grafo) == flujo_maximo(info_flujo)

def armar_grafo_hollander(g):
    grafo = Grafo(es_dirigido=True)

    grafo.agregar_vertice("superfuente")
    grafo.agregar_vertice("supersumidero")

    for v in g:
        grafo.agregar_vertice(v)

    for v in g:

        for w in g.adyacentes(v):

            if v == w:
                continue

            if g.estan_unidas(w, v):
                grafo.agregar_vertice(f"intermedio_{w}_{v}")
                grafo.agregar_arista(w, f"intermedio_{w}_{v}", g.obtener_peso(w, v))
                grafo.agregar_arista(f"intermedio_{w}_{v}", v, g.obtener_peso(w, v))
                continue

            grafo.agregar_arista(v, w, g.obtener_peso(v, w))

    for v in g:
        if w(v) > 0:
            grafo.agregar_arista("superfuente", v, w(v))

        if w(v) < 0:
            grafo.agregar_arista(v, "supersumidero", -w(v))

    return grafo

def demanda_total(grafo):
    demanda = 0

    for v in grafo:
        if w(v) < 0:
            demanda += w(v)

    return -demanda

def flujo_maximo(info_flujo):
    flujo_max = 0

    for arista, flujo in info_flujo.items():
        v, w = arista

        if w == "supersumidero":
            flujo_max += flujo

    return flujo_max

# 7 Encuesta [Falta]
def encuesta(dicc_personas_compras, min_preg, max_preg, min_prod, max_prod):
    red_transporte = armar_grafo_encuesta(dicc_personas_compras, min_preg, max_preg, min_prod, max_prod)
    info_flujo = FordFulkerson(red_transporte, "superfuente", "supersumidero")
    return flujo_maximo(info_flujo) == cotas_precio() + cotas_preguntas()

def armar_grafo_encuesta(dicc_personas_compras, min_preg, max_preg, min_prod, max_prod):
    grafo = Grafo(es_dirigido = True)

    grafo.agregar_vertice("fuente")
    grafo.agregar_vertice("sumidero")

    # Agrego vertices y aristas
    for persona, compras in dicc_personas_compras.items():
        grafo.agregar_vertice(persona)
        grafo.agregar_arista("fuente", persona, max_preg - min_preg)

        for prod in compras:
            if prod not in grafo:
                grafo.agregar_vertice(prod)

            grafo.agregar_arista(persona, prod, 1)

            grafo.agregar_arista(prod, "sumidero", max_prod - min_prod)

    
    # Agrego Cotas
    grafo.agregar_vertice("superfuente")
    grafo.agregar_vertice("supersumidero")

    for p, compras in dicc_personas_compras.items():
        grafo.agregar_arista("superfuente", p, min_prod)

        for c in compras:
            grafo.agregar_arista("superfuente", c, min_preg)

    return grafo
