"""
Tenemos un grafo no dirigido que representa una grilla de n × n. Definimos que un vértice en la fila i y columna j es el vértice (i, j).
Todos los vértices tienen exactamente 4 adyacentes, salvo los de los bordes, es decir los de la primera y última fila o columna.

Implementar una función que dado el grafo y m puntos iniciales distintos en la grilla (i1 , j1 ), · · · , (im , jm ), determine si existen m
caminos disjuntos (de vértices) donde cada uno comience en un punto inicial, y termine en m puntos diferentes del borde. En los
ejemplos del dorso, el de la izquierda tiene solución (la cuál se muestra) mientras que el de la derecha no tiene solución. Utilizar
redes de flujo para resolver este problema. Indicar y justificar la complejidad del algoritmo implementado. Ejemplo en dorso de examen2025-c1-2.
"""
def caminos_disjuntos(grafo, puntos):
    red_transporte = armar_red(grafo, puntos)
    info_flujo = FordFulkerson(red_transporte, "fuente", "sumidero")

    suma_flujo = 0
    for arista, flujo in info_flujo.items():
        _, y, _ = arista

        if y == "sumidero":
            suma_flujo += flujo

    return suma_flujo == len(puntos)

def armar_red(grafo, puntos):
    # Parto vertices en v_entrada y v_salida
    red = Grafo()

    red.agregar_vertice("fuente")
    red.agregar_vertice("sumidero")

    for v in grafo:
        red.agregar_vertice(f"{v}_entrada")

        if v in puntos:
            red.agregar_arista("fuente",f"{v}_entrada", 1)

    for v in grafo:
        red.agregar_vertice(f"{v}_salida")
        red.agregar_arista(f"{v}_entrada",f"{v}_salida", 1)

    for v in grafo:
        for w in grafo.adyacentes(v):
            red.agregar_arista(f"{v}_salida", f"{w}_entrada", 1)

    vertices_borde = obtener_sin_salida(grafo)
    for vertice in vertices_borde:
        red.agregar_arista(f"{vertice}_salida", "sumidero", 1)

    return red

def obtener_sin_salida(grafo):
    borde = set()

    for v in grafo:
        if 2 <= len(grafo.adyacentes(v)) <= 3:
            borde.add(v)

    return borde

# O(V * E^2) -> Por usar Ford-Fulkerson

"""
Alan y Bárbara están conviviendo en conjunto con n - 2 amigos (es decir, son n personas conviviendo). Deben
organizar quién cocinará cada una de las próximas n cenas (una persona debe cocinar sí o sí cada día, obviamente
no tiene que ser siempre la misma). Hay que considerar que cada persona desea cocinar a lo sumo 2 noches de estas
n, y que cada uno de ellos tiene planes que pueden hacer que algunas noches no puedan encargarse de la cena.
Contando con la información de quién puede cada noche, ¿es posible asignar un encargado/a de la cocina para
cada una de las noches, sin que nadie cocine más de 2 de estas? ¿Cómo? Implementar un algoritmo que, utilizando
redes de flujo resuelva el problema (determine si se puede hacer una asignación, y si es así que nos indique
tal asignación). Indicar y justificar la complejidad del algoritmo implementado en las variables del problema.

Grafo modelado:
- Una superfuente unida a los vertices que representan a cada persona, con aristas de peso 2.

      Alan
    /
SF --> Barbara
    \
     Otro

Cada una se estas personas tiene una arista a cada día que puede cocinar, con peso 1.


      Alan  ---------> d1
    /              \
SF --> Barbara  ---> d2
    \              /
     Otro ----------> d3

Y cada día tiene una arista al supersumidero con peso 1.
      Alan  ---------> d1 --\
    /              \
SF --> Barbara  ---> d2 ----> SS
    \              /
     Otro ----------> d3 ---/

Calculando el flujo máximo, obtendremos una posible asignación entre personas -> días que cocinan.
Hay una asignación válida si la suma de todas las aristas que llegan al sumidero es igual a la
cantidad de días que hay para cocinar. En caso contrario, no hay asignación válida.
"""
def asignar_dias_cocina(dicc_personas_dias: dict) -> dict:
    # diccionario = {"nombre_persona": ["lunes", "miercoles", "sabado"], ...}
    red_transporte = armar_red_cocina(dicc_personas_dias)
    info_flujo = FordFulkerson(red_transporte, "superfuente", "supersumidero")

    llegadas_sumidero = obtener_llegadas_sumidero(info_flujo)

    if llegadas_sumidero != len(dicc_personas_dias):
        return None

    return obtener_asignaciones_persona_dias(info_flujo, dicc_personas_dias)

def armar_red_cocina(dicc_personas_dias):
    grafo = Grafo()

    grafo.agregar_vertice("superfuente")
    grafo.agregar_vertice("supersumidero")

    for persona, _ in dicc_personas_dias.items():
        grafo.agregar_vertice(persona)
        grafo.agregar_arista("superfuente", persona, 2)

    set_dias = set()

    for persona, dias in dicc_personas_dias.items():
        for dia in dias:

            if dia not in grafo:
                grafo.agregar_vertice(dia)  

            grafo.agregar_arista(persona, dia, 1)
            set_dias.add(dia)

    for dia in set_dias:
        grafo.agregar_arista(dia, "supersumidero", 1)

    return grafo

def obtener_llegadas_sumidero(info_flujo):
    llegadas = 0

    for arista, flujo in info_flujo.items():
        v, w = arista

        if w == "supersumidero":
            llegadas += flujo

    return llegadas

def obtener_asignaciones_persona_dias(info_flujo, personas_dias):
    asignaciones = {p: [] for p in personas_dias}

    for arista, flujo in info_flujo.items():
        persona, dia = arista

        if persona in personas_dias:
            if flujo != 0:
                asignaciones[persona].append(dia)

    return asignaciones

"""
Para poder cortar con el juego del rival, Scaloni cuenta con información precisa minuto a minuto. En un momento dado,
 tiene la información perfecta de qué jugador puede darle un pase a cuál otro (independientemente de quién tenga la
 pelota) o marcar un gol. Scaloni quiere saber a qué jugador, o jugadores, es indispensable marcar para evitar que
 nos marquen un gol. Suponiendo que una jugada arranca en el arquero contrario, y que se tiene la información de
 qué jugador de ese equipo puede pasarle la pelota a cuál/es otro/s (incluyendo al arquero), considerando que esto
 no es necesariamente recíproco (no todos los jugadores pueden hacer los mismos pases o goles, ¿o vos podés dar
 los mismos pases que Messi?), y cuáles jugadores podrían marcar un gol en ese momento, indicar cuáles son los
 mínimos jugadores contrarios a marcar de tal forma que no sea posible que nos marquen un gol (no podemos marcar
 al arquero). Resolver este problema utilizando redes de flujo. Pueden suponer que la función flujo(red, s, t)
 les devuelve tanto la asignación de flujo a cada arista, como también la Red Residual resultante de aplicar
 el algoritmo de Ford-Fulkerson. Indicar y justificar la complejidad del algoritmo planteado. Para todo el
 problema, considerar que, si bien hay un único arquero, podrían haber n jugadores de campo (simplemente para
 no quedarse con que son 10 nada más).
"""

# Corte Mínimo

def minimos_jugadores_marcar(info_jugadores):
    # info_jugadores = {"arquero": ["jugador1","jugador2"], "jugador2":["gol"]}

    red_transporte, jugadores = armar_grafo_jugadores(info_jugadores)

    info_flujo, red_residual = flujo(red_transporte, "arquero_out", "supersumidero")

    min_corte = encontrar_corte_minimo(red_residual, jugadores, "arquero_out")

    return min_corte

def armar_grafo_jugadores(info_jugadores):
    grafo = Grafo(es_dirigido=True)

    grafo.agregar_vertice("supersumidero")

    set_jugadores = devolver_set_jugadores(info_jugadores)

    for jugador in set_jugadores:
        if jugador == "arquero":
            grafo.agregar_vertice(f"{jugador}_out")
        else:
            grafo.agregar_vertice(f"{jugador}_in")
            grafo.agregar_vertice(f"{jugador}_out")

            grafo.agregar_arista(f"{jugador}_in", f"{jugador}_out", 1)

    for jugador, pases in info_jugadores.items():
        for pase in pases:

            if pase == "gol":
                grafo.agregar_arista(f"{jugador}_out", "supersumidero", float("inf"))

            else:
                grafo.agregar_arista(f"{jugador}_out", f"{pase}_in", float("inf"))

    return grafo, set_jugadores

def encontrar_corte_minimo(red_residual, jugadores, s):
    visitados = bfs_alternativo(red_residual, s)
    corte_minimo = set()

    for jugador in jugadores:
        if f"{jugador}_in" in visitados and f"{jugador}_out" not in visitados:
            corte_minimo.add(jugador)

    return corte_minimo
    

def devolver_set_jugadores(info_jugadores):
    set_jugadores = set()

    for jugador, pases in info_jugadores.items():
        for pase in pases:
            if pase != "gol":
                set_jugadores.add(pase)

        set_jugadores.add(jugador)

    return set_jugadores

def bfs_alternativo(grafo, s):
    visitados = set()
    cola = Cola()

    visitados.add(s)
    cola.encolar(s)

    while len(cola) != 0:
        v = cola.desencolar()

        for w in grafo.adyacentes(v):
            if w in visitados:continue
            visitados.add(w)
            cola.encolar(w)

    return visitados

"""
Tito trabaja para la mafia. Debe llevar en camiones de caudales el dinero recaudado por la organización a modo de devolver favores adiferentes estaciones de p olicía. Entre diferentes rutas puede tener que cambiar de camión (para no ser fácilmente detectado), donde cada camión puede tener diferente capacidad. Además, en algunos puntos (escondites de la mafia) puede recoger más dinero.

Tito entonces cuenta con un grafo dirigido con las diferentes rutas, y puntos donde pueda tener que ir cambiando de camión según como cambie de ruta. El grafo es pesado y las aristas tienen como peso la capacidad del camión de caudales a usar por esa ruta. En cada vértice tenemos un punto donde podría (o no) poder recoger dinero o tener que dejar un agradecimiento, lo cual está modelado con un valor w(v) (si es positivo, al pasar por allí podemos recoger dinero, si es negativo es que debemos dejar un agradecimiento, si es 0, es simplemente un punto de cambio de camión y nada más). Tito puede comenzar cada recorrido desde donde desee, si bien tiene sentido ir empezando desde algún escondite. Usando redes de flujo, implementar un algoritmo que reciba dicho grafo y determine si es posible pagar todos los agradecimientos correspondientes. No es necesario indicar cómo serían los recorridos. Indicar y
justificar la complejidad del algoritmo implementado. El análisis de la complejidad debe ser completo.
"""

# Circulaciones con Demanda
def tito(grafo):
    red_transporte = armar_grafo_tito(grafo)
    info_flujo = FordFulkerson(red_transporte, "superfuente", "supersumidero")
    flujo_maxino = obtener_flujo_maximo(info_flujo)
    demanda_total = obtener_demanda_total(grafo)
    return flujo_maxino == demanda_total

def armar_grafo_tito(grafo):
    red = grafo.copy()

    red.agregar_vertice("superfuente")
    red.agregar_vertice("supersumidero")

    for v in grafo:
        if w(v) > 0:
            red.agregar_arista("superfuente", v, w(v))
        if w(v) < 0:
            red.agregar_arista(v, "supersumidero", w(v))

    return red

def obtener_flujo_maximo(info_flujo):
    max_flujo = 0 # Suma flujo que sale de superfuente

    for arista, flujo in info_flujo.items():
        v, _ = arista

        if v == "superfuente":
            max_flujo += flujo

    return max_flujo

def obtener_demanda_total(grafo):
    demanda_total = 0

    for v in grafo:
        if w(v) < 0:
            demanda_total += w(v)

    return -demanda_total

"""
Sea V es la cantidad total de puntos de agradecimiento, de recaudación de dinero y puntos de cambio.
Sea E es la cantidad de rutas mas las nuevas aristas agregadas a la red de transporte.

La complejidad de Ford-Fulkerson es O(V * E²), donde  y 
"""

"""
Un plan de piso consiste de n interruptores y n luces con sus ubicaciones. Además, un diseño de iluminación es una asignación de interruptores y luces (qué luces controla cada interruptor). Un plan de piso es ergonómico si para él existe al menos un diseño de iluminación ergonómico. Que un diseño sea ergonómico significa que, para cada interruptor de luz que haya, este maneje una única luz (lámpara, lamparita, etc.), y esa luz sea además visible desde el lugar donde está el interruptor. En los ejemplos del dorso de este enunciado, el ejemplo de la izquierda es ergonómico, pero el de la derecha no. Implementar, utilizando redes de flujo, un algoritmo ergonomicidad(interruptores, luces) que permita determinar si el plan es ergonómico, o no. En caso que lo sea, devolver las asignaciones de (interuptor, luz) que correspondan. Suponer que existe una función visible(interruptor, luz) que determina si la luz es visible desde el interruptor, y que dicha función ejecuta en tiempo constante. Indicar y justificar la complejidad del algoritmo implementado. El análisis de la complejidad debe ser completo.
"""

def ergonomicidad(interruptores: set, luces: set):
    red_transporte = armar_grafo_ergo(interruptores, luces)
    info_flujo = FordFulkerson(red_transporte, "superfuente", "supersumidero")
    lista_asignaciones = asignar(info_flujo, interruptores)

    return lista_asignaciones if len(lista_asignaciones) == len(luces) else None

def armar_grafo_ergo(interruptores, luces):
    red = Grafo(es_dirigido = True)

    red.agregar_vertice("superfuente")
    red.agregar_vertice("supersumidero")

    for interruptor in interruptores:
        red.agregar_vertice(interruptor)
        red.agregar_arista("superfuente", interruptor, 1)

    for luz in luces:
        red.agregar_vertice(luz)

        for interruptor in interruptores:
            if visible(interruptor, luz):
                red.agregar_arista(interruptor, luz, 1)

        red.agregar_arista(luz, "supersumidero", 1)

    return red

def asignar(info_flujo, interruptores):
    asignaciones = []

    for arista, flujo in info_flujo.items():
        v, w = arista

        if v in interruptores and flujo > 0:
            asignaciones.append((v, w))

    return asignaciones

# Complejidad: sea I la cantidad de interruptores y L la cantidad de luces.
# Armar el grafo cuesta O(I + L * I) = O(L * I)
# La red de transporte tiene I + L vertices y una cantidad de aristas aproximadamente
# igual a I + I² + L aristas.
# Sean V = I + L la cantidad de vertices y E = L * I la cantidad de aristas.
# Ejecutar el algoritmo de FordFulkerson es O(V * E²).
# Hacer las asignaciones es O(E).
# Finalmente:

# T(I, L) = O(L * I) + O((L + I) * (L*I)²) + O(L * I) = O((L + I) * L⁴*I²) = O(L⁵ + I³)

# Circulaciones con Demanda:
def el_regreso_del_gerente_hollander(grafo):
    red_transporte = armar_grafo_hollander(grafo)
    info_flujo = FordFulkerson(grafo, "superfuente", "supersumidero")

    demanda_total = obtener_demanda_total(grafo)
    flujo_maximo = obtener_flujo_maximo(info_flujo)

    return demanda_total == flujo_maximo

def armar_grafo_hollander(grafo):
    red = grafo.copy()

    red.agregar_vertice("superfuente")
    red.agregar_vertice("supersumidero")

    for v in grafo:
        if w(v) > 0:
            red.agregar_arista("superfuente", v, w(v))
        if w(v) < 0:
            red.agregar_arista(v, "supersumidero", w(v))

    return red

def obtener_demanda_total(grafo):
    demanda_total = 0

    for v in grafo:
        if v < 0:
            demanda_total += w(v)

    return -demanda_total

def obtener_flujo_maximo(info_flujo):
    flujo_max = 0

    for arista, flujo in info_flujo.items():
        v, w = arista

        if w == "supersumidero":
            flujo_max += flujo

    return flujo_max

"""
Dado un flujo máximo de un grafo, implementar un algoritmo que, si se le aumenta la capacidad a una artista, permita obtener el nuevo flujo máximo en tiempo lineal en vértices y aristas. Indicar y justificar la complejidad del algoritmo implementado.
"""
def nuevo_flujo(red_residual, s, t) -> int:
    hay_camino_s_t = verificar_camino(red_residual, s, t)

    return obtener_flujo(red_residual, t) if not hay_camino_s_t else 1 + obtener_flujo(red_residual, t)

def verificar_camino(red_residual, s, t):
    cola = Cola()
    visitados = set()
    camino = []

    cola.encolar(s)
    visitados.add(s)
    camino.append(s)

    while len(cola) > 0:
        x = cola.desencolar()

        if x == t:
            return True

        for w in red_residual.adyacentes(x):
            if w in visitados: continue

            cola.encolar(w)
            visitados.add(w)
            camino.append(w)

    return False

def obtener_flujo(grafo, t):
    flujo = 0

    for w in grafo.adyacentes(t):
        flujo += grafo.obtener_peso(t, w)

    return flujo

def turnos(medicos: dict, pacientes: dict) -> list[tuple[str, str]]:
    # medicos = [ {m1: {especialidad: str, horarios: {10,11,12} }} , ...]
    # pacientes = [ {p1: {especialidad: str, horarios: {10,11,12} }} , ...]
    
    red_transporte, set_nombres = armar_grafo_turnos(medicos, pacientes)
    info_flujo = FordFulkerson(red_transporte, "superfuente", "supersumidero")
    
    asignaciones_paciente_medico = asignar_pacientes(info_flujo, set_nombres)

    return asignaciones_paciente_medico

def armar_grafo_turnos(medicos, pacientes):
    red = Grafo(es_dirigido=True)

    red.agregar_vertice("superfuente")
    red.agregar_vertice("supersumidero")

    lista_vertices_medicos = []

    for diccionario_medicos in medicos:
        for nombre, info in diccionario_medicos.items():

            for horario in info["horarios"]:
                lista_vertices_medicos.append(((nombre, horario), info["especialidad"]))
                red.agregar_vertice((nombre, horario))
                red.agregar_arista((nombre, horario), "supersumidero", 1)

    nombre_pacientes = set()

    for diccionario_paciente in pacientes:
        for nombre, info in diccionario_paciente.items():
            nombre_pacientes.add(nombre)

            red.agregar_vertice(nombre)
            red.agregar_arista("superfuente", nombre, 1)

            for medico_horario, especialidad in lista_vertices_medicos:
                if info["especialidad"] == especialidad and info["horarios"] == medico_horario[1]:
                    red.agregar_arista(nombre, medico_horario, 1)

    return red, nombre_pacientes

def asignar_pacientes(info_flujo, nombres):
    lista_asigaciones = []

    for arista, flujo in info_flujo.items():
        v, w = arista

        if v in nombres and flujo > 0:
            lista_asigaciones.append((v, w[0]))

    return lista_asigaciones


# 1
def reconstruir_residual(red: Grafo, flujos: dict) -> Grafo:
    red_residual = Grafo(es_dirigido=True, vertices_init=red.obtener_vertices())

    aristas_agregar = []

    for v in red:
        for w in red.adyacentes(v):

            if red.obtener_peso(v, w) == flujos[(v, w)]:
                aristas_agregar.append((w, v, flujos[(v, w)]))

            else:
                if flujos[(v, w)] != 0:
                    aristas_agregar.append((w, v, flujos[(v, w)]))

                aristas_agregar.append((v, w, red.obtener_peso(v, w) - flujos[(v, w)]))

    for arista in aristas_agregar:
        v, w, peso = arista

        red_residual.agregar_arista(v, w, peso)

    return red_residual

# Complejidad: O(V + E)

# 2
def camino_aumento(red_residual, s, t) -> list:
    # Camino aumento: Un camino de aumento empieza en la fuente y termina en el sumidero y solo usa aristas que no están llenas todavía.
    # Hay que hacer BFS desde la fuente hasta el sumidero. No van a haber aristas sin flujo, porque en la red ya estarían eliminadas.
    cola = Cola()
    visitados = set()
    padres = {}

    cola.encolar(s)
    visitados.add(s)
    padres[s] = None

    while len(cola) > 0:
        v = cola.desencolar()

        if v == t:
            visitados.add(v)
            break

        for w in red_residual.adyacentes(v):
            if w in visitados: continue
            cola.encolar(w)
            visitados.add(w)
            padres[w] = v

    if t not in visitados:
        return []

    camino = []

    actual = t
    while actual != s:
        camino.append(actual)
        actual = padres[actual]

    camino.append(s)

    return camino[::-1]

# 3
"""
Modelo para grafos dirigidos:
Tenemos que agarrar el grafo, y que todas las aristas tenga peso (flujo máximo a transportar) 1. De
esta manera, nos aseguramos que, al aplicar el algoritmo de Ford-Fulkerson, cada arista se usa a lo
sumo una sola vez, pero los nodos se podrían usar más de una vez. El máximo número de caminos disjuntos
es igual al flujo que le llega al sumidero 't'. El orden temporal, siendo 'V' la cantidad de vertices y
'E' la cantidad de aristas, es O(V * E), gracias al uso de el algoritmo de Ford-Fulkerson en un grafo
en el cual todas las aristas tienen peso 1.
"""
def cantidad_caminos_disjuntos(grafo, s, t):
    grafo = adaptar_grafo(grafo)
    info_flujo = FordFulkerson(grafo, s, t)

    cantidad_caminos = 0

    for arista, flujo in info_flujo.items():
        v, w = arista
        if w == t and flujo != 0:
            cantidad_caminos += 1

    # No lo pide, pero para practicar: reconstruir caminos
    lista_caminos = reconstruir_caminos(info_flujo, s, t, cantidad_caminos)

    return cantidad_caminos

def adaptar_grafo(grafo):
    g = Grafo(es_dirigido=True, vertices_init=grafo.obtener_vertices())

    for v in grafo:

        for w in grafo.adyacentes(v):
            # Eliminar Bucles
            if v == w:
                continue

            # Eliminar Antiparalelas
            if grafo.estan_unidas(w, v):
                g.agregar_vertice(f"intermedio_{w}_{v}")
                g.agregar_arista(v, f"intermedio_{w}_{v}", 1)
                g.agregar_arista(f"intermedio_{w}_{v}", w, 1)
                continue

            g.agregar_arista(v, w, 1)

    # Una sola fuente y un solo sumidero: en este caso, no hace falta.
    return g

def reconstruir_caminos(info_flujo, s, t, cant_caminos) -> list[list]:
    lista_caminos = []
    aristas_usadas = set()

    sucesores = {}
    for arista, flujo in info_flujo.items():
        # O(E)
        v, w = arista

        if flujo <= 0: continue

        if v not in sucesores:
            sucesores[v] = [w]
        else:
            sucesores[v].append(w)

    i = 0
    while i < cant_caminos:
        # O(# Caminos * E)
        camino_actual = [s]
        actual = s

        while actual != t:
            for sucesor in sucesores[actual]:
                if (actual, sucesor) not in aristas_usadas and info_flujo[(actual, sucesor)] > 0:
                    camino_actual.append(sucesor)
                    aristas_usadas.add((actual, sucesor))

                    actual = sucesor
                    break

        lista_caminos.append(camino_actual)
        i += 1

    lista_caminos_sin_itermedios = []

    for camino in lista_caminos:
        # O(E) todos los caminos, no por cada iteracion
        lista_caminos_sin_itermedios.append([v for v in camino if "intermedio" not in v])

    return lista_caminos_sin_itermedios

"""
Para grafo no dirigidos. La idea es la misma, pero tenemos que modificar el grafo de la siguiente manera:
lo tenemos que hacer dirigido. Para esto, por cada arista, metemos un vertice intermedio. De esta manera,
nos aseguramos que no existan aristas antiparalelas.
"""
def adaptar_grafo_no_dirigido(grafo):
    g = Grafo(es_dirigido = True, vertices_init = grafo.obtener_vertices())

    for v in grafo:
        for w in grafo.adyacentes(v):

            # elimino bucles
            if v == w:
                continue

            # elimino antiparalelas
            if not g.estan_unidas(v, w):
                g.agregar_vertice(f"intermedio_{v}_{w}")
                g.agregar_arista(v, f"intermedio_{v}_{w}", 1)
                g.agregar_arista(f"intermedio_{v}_{w}", w, 1)

                g.agregar_arista(w, v, 1)

            # no hace falta una sola fuente y sumidero

    return g

# 4
# Sean A la cantidad de alumnos y L la cantidad de libros. Como mucho, L = 10A, lo cual hace que no sea una variable en el problema.
def libros(dicc_alumnos_libros_de_interes) -> dict:
    red_transporte = armar_grafo_libros(dicc_alumnos_libros_de_interes)
    info_flujo = FordFulkerson(red_transporte, "superfuente", "supersumidero") # O(V * E) = O(A * A) = A², pues aristas están acotadas en un rango fijo de valores, que no dependen de las variables del problema.
    return asignacion_libros(info_flujo, dicc_alumnos_libros_de_interes)

# Complejidad total: O(A) + O(A²) + O(A) = O(A²)

def armar_grafo_libros(dicc_alumnos_libros):
    # O(A)
    grafo = Grafo(es_dirigido=True)

    grafo.agregar_vertice("superfuente")
    grafo.agregar_vertice("supersumidero")

    for alumno, libros_de_interes in dicc_alumnos_libros.items():
        grafo.agregar_vertice(alumno)
        grafo.agregar_arista("superfuente", alumno, 10)

        for libro in libros_de_interes:
            if libro not in grafo:
                grafo.agregar_vertice(libro)
                grafo.agregar_arista(libro, "supersumidero", 3)

            grafo.agregar_arista(alumno, libro, 1)

    return grafo

def asignacion_libros(info_flujo, alumnos):
    # O(E) = O(A)
    asignaciones = {v: [] for v in alumnos}

    for arista, flujo in info_flujo.items():
        v, w = arista

        if v in alumnos and flujo > 0:
            asignaciones[v].append(w)

    return asignaciones


def satelites_a_quitar(red: Grafo):
    red_transporte, satelites= armar_grafo_tierra(red)
    info_flujo, red_residual = FordFulkerson(red_transporte, "nave_out", "tierra_in")

    return corte_minimo(red_residual, "nave_out", satelites)

def armar_grafo_tierra(red):
    grafo = Grafo(es_dirigido=True)
    satelites = set()

    for v in red:
        if v != "tierra":
            grafo.agregar_vertice(f"{v}_out")

        if v != "nave":
            grafo.agregar_vertice(f"{v}_in")

        if v != "nave" and v != "tierra":
            grafo.agregar_arista(f"{v}_in", f"{v}_out", 1)
            satelites.add(v)

    for v in red:
        for w in red.adyacentes(v):
            if v == "tierra" or w == "nave": continue
            grafo.agregar_arista(f"{v}_out", f"{w}_in", float("inf"))

    return grafo, satelites

def corte_minimo(red_transporte, s, satelites):
    visitados_bfs = bfs_alternativo(red_transporte, s)
    satelites_minimos = set()

    for v in satelites:
        if f"{v}_in" in visitados_bfs and f"{v}_out" not in visitados_bfs:
            satelites_minimos.add(v)

    return satelites_minimos, len(satelites_minimos)

def bfs_tierra(red_transporte, s):
    visitados = set()
    cola = Cola()


