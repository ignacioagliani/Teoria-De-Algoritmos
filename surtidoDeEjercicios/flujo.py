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
