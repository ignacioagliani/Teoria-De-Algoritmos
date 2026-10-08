def fibo_log(n:int) -> tuple[int, int]:
    if n == 0:
        return 0, 1
    if n == 1:
        return 1, 1

    k, k1 = fibo_log(n // 2)

    if n % 2 == 0:
        return k * ((2*k1) - k), (k1 ** 2) + (k ** 2)

    return (k1 ** 2) + (k ** 2), k * ((2*k1) - k) + (k1**2) + (k**2)

# n impar F(n + 1) = F(n + 1 - 1) + F(n - 2 + 1)
# F(n + 1) = F(n) + F(n - 1)
# F(n + 1) = k * ((2*k1) - k) + (k1**2) + (k**2)

def minimizar_aulas(charlas: tuple[int, int]) -> list[list[tuple[int, int]]]:
    if len(charlas) == 0: return charlas

    charlas = sorted(charlas, key=lambda x: x[0])
    usadas = [[charlas[0]]]

    for charla in charlas[1:]:
        alcanzan_aulas = False
        for usada in usadas:
            if son_compatibles(charla, usada[-1]):
                usada.append(charla)
                alcanzan_aulas = True
                break

        if not alcanzan_aulas:
            usadas.append([charla])

    return usadas

def son_compatibles(actual, ultima):
    return actual[0] >= ultima[1]

"""
Implementar un algoritmo greedy que permita obtener el Independent Set máximo (es decir, que contenga la mayor
cantidad de vértices) para el caso de un árbol (en el contexto de teoría de grafos, no un árbol binario).
Indicar y justificar la complejidad del algoritmo implementado. Justificar por qué se trata de un algoritmo
greedy. Indicar si el algoritmo siempre da solución óptima. Si lo es, explicar detalladamente, sino dar un
contraejemplo.

Complejidad O(V^2).
Es un algoritmo greedy ya que iterativamente se sigue la regla: "Siempre que puedo, coloco en el independent
set al vertice con menor cantidad de adyacentes". Ese es nuestro óptimo local. Se sigue esta regla hasta que
no queden más vertices en el grafo. Por lo tanto, como se tiene una regla sencilla que tiene como objetivo
acumular óptimos locales para llegar a un óptimo global, el algoritmo puede considerarse Greedy.

Para el caso de árboles, el algortimo da la solución óptima. Si metemos a cualquier
nodo que no es una hoja, nos imposibilita el uso de como mínimo dos nodos. En cambio, si siempre
vamos metiendo hojas, solo imposibilitamos el uso de un nodo. Esto hace que la cantidad de candidatos
que reducimos es simpre la mínima.
"""

def ind_set_max_greedy(grafo):
    ind_set = set()

    while len(grafo) > 0:
        vertice_menor_grado, _ = ovmg(grafo)
        ind_set.add(vertice_menor_grado)
        eliminar_vertices(grafo, vertice_menor_grado)

    return ind_set

def ovmg(grafo):
    grados = {v: 0 for v in grafo}
    for v in grafo:
        grados[v] = len(grafo.adyacentes(v))

    v, cnt = None, float("inf")
    for v in grados:
        if cnt > grados[v]:
            v, cnt = v, grados[v]

    return v, cnt

def eliminar_vertices(grafo, v):
    for w in grafo.adyacentes(v):
        grafo.borrar_vertice(w)
    grafo.borrar_vertice(v)

def mochila_peso(elementos, W, P):
    # elementos = (valor, precio, peso)
    # OPT[i][w][p] = max(V_i + OPT[i - 1][w - W[i]][p - P[i]], opt[i - 1][w][p]) si w - W[i] >= 0 y p - P[i] >= 0, else opt[i - 1][w][p]
    opt = [[[0 for _ in range(P + 1)] for _ in range(W + 1)] for _ in range(len(elementos) + 1)]

    for i in range(1, len(elementos) + 1):
        for w in range(1, W + 1):
            for p in range(1, P + 1):

                if w - elementos[i - 1][2] >= 0 and p - elementos[i - 1][1] >= 0:
                    opt[i][w][p] = max(elementos[i - 1][0] + opt[i - 1][w - elementos[i - 1][2]][p - elementos[i - 1][1]] , opt[i - 1][w][p])
                
                else:
                    opt[i][w][p] = opt[i - 1][w][p]

    return reconstruir(opt, elementos, W, P, len(elementos))

def reconstruir(opt, elementos, W, P, i):
    mochi = []

    while i > 0:
        if W - elementos[i - 1][2] >= 0 and P - elementos[i - 1][1] >= 0 and elementos[i - 1][0] + opt[i - 1][W - elementos[i - 1][2]][P - elementos[i - 1][1]] > opt[i - 1][W][P]:
            mochi.append(elementos[i - 1])
            W -= elementos[i - 1][2]
            P -= elementos[i - 1][1]
        
        i -= 1

    return mochi[::-1]

def mas_cerca_k(arr, elemento, k):
    if len(arr) <= k:
        return arr

    if k == 0:
        return []

    idx_mas_cercano = _mas_cerca_k(arr, elemento, 0, len(arr) - 1)
    return k_mas_cercanos(arr, elemento, idx_mas_cercano, k)

def _mas_cerca_k(arr, elemento, ini, fin):
    if fin - ini == 1:
        return ini if abs(elemento - arr[ini]) < abs(elemento - arr[fin]) else fin

    medio = (ini + fin) // 2

    if arr[medio] == elemento:
        return medio

    if arr[medio] > elemento:
        return _mas_cerca_k(arr, elemento, ini, medio)

    return _mas_cerca_k(arr, elemento, medio + 1, fin)

def k_mas_cercanos(arr,elemento, idx_mas_cercano, k):
    i, j = idx_mas_cercano + 1, idx_mas_cercano - 1
    contador = 1
    cercanos = [arr[idx_mas_cercano]]

    while contador < k:
        if i < len(arr) and abs(elemento - arr[i]) < abs(elemento - arr[j]):
            cercanos.append(arr[i])
            i += 1
        else:
            if j >= 0:
                cercanos.append(arr[j])
                j -= 1

        contador += 1

    return cercanos

"""
Analicemos la siguiente variante del problema de scheduling que vimos en clase. Tenemos un procesador que puede
 operar 24 horas al día, todos los días. Tenemos diferentes tareas, donde cada una tiene un horario de inicio
   y fin fijos. Si se decide realizar una determinada tarea, esta se realiza todos los días. Considerar 
   que algunos trabajos pueden empezar antes de la medianoche y terminar luego de medianoche, y
     he aquí la diferencia con el problema de scheduling que vimos en clase. Dada una lista de n
       tareas, implementar un algoritmo greedy que nos devuelva el listado de mayor cantidad de 
       tareas que se puedan realizar, considerando que el procesador solo puede ejecutar una tarea en
         un determinado momento. Indicar y justificar la complejidad del algoritmo. Justificar por qué es
           un algoritmo Greedy. ¿El algoritmo da siempre la solución óptima? Si lo hace, justificar, si no
             dar un contraejemplo. Por ejemplo, si tenemos las tareas definidas por los siguientes intervalos:
               (6 P.M., 6 A.M.), (9 P.M., 4 A.M.), (3 A.M., 2 P.M.), (1 P.M., 7 P.M.) La
                 solución óptima sería elegir el trabajo de (9 P.M., 4 A.M.) y el de (1P.M., 7 P.M.).
"""
def sched_circ(tareas: tuple[int, int]):
    # Tareas -> mi 0 son las 0 A.M y mis 23 son 11 P.M
    tareas = sorted(tareas, key=lambda x: x[1])
    circulares = [t for t in tareas if t[0] > t[1]]
    normales = [t for t in tareas if t[0] < t[1]]

    mejor = mejor_en_ventana(-float("inf"), float("inf"), normales) # Sin circulares

    for t in circulares:
        ini, fin = t
        candidato = [t] + mejor_en_ventana(fin, ini, normales)
        if len(mejor) < len(candidato):
            mejor = candidato

    return mejor

def mejor_en_ventana(desde, hasta, normales):
    mejores, fin_anterior = [], desde

    for t in normales:
        ini, fin = t
        if ini >= fin_anterior and fin <= hasta:
            fin_anterior = fin
            mejores.append(t)

    return mejores

# DYC
"""
Todos los años la asociación de Tiro con Arco profesional realiza una preclasificación de los n jugadores que terminaron en las mejores posiciones del ranking para un evento exclusivo. En la tarjeta de invitación quieren adjuntar el número de posición en la que está actualmente y a cuántos rivales invitados logró superar en el ranking, en comparación al ranking del año pasado. Contamos con un listado que tiene el nombre del jugador y la posición del ranking del año pasado ordenado por el ranking actual. Implementar un algoritmo que dada la lista mencionada, devuelva (por ejemplo, en un diccionario) a cuántos rivales ha superado cada uno de los invitados. Para realizar esto de forma eficiente, recomendamos utilizar División y Conquista.

Ejemplo: LISTA: [(A, 3), (B, 4), (C, 2), (D, 8), (E, 6), (F, 5)]. Se puede ver que el jugador A pasó del 3er lugar al 1er lugar, superando al jugador C. El jugador B llegó al segundo lugar y superó al jugador C. El jugador C no logró superar a ninguno de los invitados (si bien se encuentra en la tercera posición, ya tenía el año anterior mejor
{A:2, B: 2, C: 0, D: 4,E:1, F: 0}
"""
def ranking(lista: list[tuple[str, int]]) -> dict:
    rank = {n:0 for n,_ in lista}
    _, _ = inversiones(lista, rank)
    return rank

def inversiones(lista, rank):
    if len(lista) < 2:
        return lista, 0

    n = len(lista) // 2
    ord_izq, inv_izq = inversiones(lista[:n], rank)
    ord_der, inv_der = inversiones(lista[n:],rank)
    ordenado, inv_comb = combinar(ord_izq, ord_der, rank)

    return ordenado, inv_izq + inv_der + inv_comb

def combinar(ord_izq, ord_der, rank):
    ordenado, i, j, inv = [], 0, 0, 0

    while i < len(ord_izq) and j < len(ord_der):
        if ord_izq[i][1] < ord_der[j][1]:
            ordenado.append(ord_izq[i])
            i += 1

        else:
            for nombre, _ in ord_izq[i:]:
                rank[nombre] += 1
            ordenado.append(ord_der[j])
            inv += len(ord_izq) - i
            j += 1

    ordenado.extend(ord_izq[i:])
    ordenado.extend(ord_der[j:])

    return ordenado, inv

"""
Un algoritmo sencillo para multiplicar matrices de n × n demora O(n3 ). El algoritmo de Strassen (que utiliza División y Conquista) lo hace en O(nlog2 7 ). La profesora Manterola quiere implementar un algoritmo de División y Conquista que sea aún más veloz, donde divida al problema en A subproblemas de tamaño de n8 , y que juntar las soluciones parciales sea O(n2 ). ¿Cuál es el máximo A para que el orden del algoritmo sea menor que el del algoritmo de Strassen? Justificar.
"""

"""
T(n) = AT(n/B) + O(n^c)
log_B(A) < C -> O(n^c)
log_B(A) = C -> O(n^c log(n))
log_B(A) > C -> O(n^log_B(A))

Nuestro    Strassen
A = ?         A = 7
B = 8         B = 2
C = 2         C = 2

log_8(A) < log_2(7)
log_2(x) / log_2(8) < log_2(7)      -> Prop: log_A(x) = log_B(x)/log_B(A)
log_2(A)/3 < log_2(7)
log_2(A) < 3 * log_2(7)
2^{3 * log_2(7)} < a              y = lob_a(x) <-> a^y = x

Respuesta: el máximo valor es 63.
"""

"""
Implementar una función que, dado un arreglo ordenado y sin repetidos de valores enteros no negativos, obtenga el mínimo valor que no se encuentre en el arreglo. Indicar y justificar adecuadamente la complejidad del algoritmo.
Por ejemplo:

minimoExcluido([0, 1, 5]) --> 2
minimoExcluido([1, 3, 5]) --> 0
minimoExcluido([0, 1, 2, 3, 4, 5]) --> 6
minimoExcluido([0, 1, 2, 3, 4, 5, 1234567]) --> 6
"""
def minimo_excluido(arr):
    if len(arr) == 0:
        return 0
    n = _minimo_excluido(arr, 0, len(arr) - 1)
    print(n)
    return n

def _minimo_excluido(arr, ini, fin):
    if ini == fin:
        return ini + 1 if arr[ini] == ini else ini

    medio = (ini + fin) // 2
    
    if arr[medio] == medio:
        return _minimo_excluido(arr, medio + 1, fin)
    
    return _minimo_excluido(arr, ini, medio)
"""
Osvaldo es un empleado de una inescrupulosa empresa inmobiliaria, y está buscando un ascenso. Está viendo cómo se predice que evolucionará el precio de un inmueble (el cual no poseen, pero pueden comprar). Tiene la información de estas predicciones en el arreglo p, para todo día i = 1, 2, ..., n. Osvaldo quiere determinar un día j en el cuál comprar la casa, y un día k en el cual venderla (k > j), suponiendo que eso sucederá sin lugar a dudas. El objetivo, por supuesto, es la de maximizar la ganancia dada por p[k] − p[j].
"""
def osvaldo_el_especulador(p):
    return _osvaldo_el_especulador(p, 0, len(p) - 1)

def _osvaldo_el_especulador(p: list[int], ini, fin) -> int:
    if ini + 2 <= fin:
        return determinar_manual(p, ini, fin)

    medio = (ini + fin) // 2
    ini_izq, fin_izq = _osvaldo_el_especulador(p, ini, medio)
    ini_der, fin_der = _osvaldo_el_especulador(p, medio + 1, fin)
    ini_cruzado, fin_cruzado = cruzado(p, ini, medio, fin)

    return determinar_mayor(p, ini_izq, ini_der, ini_cruzado, fin_izq, fin_der, fin_cruzado)

def cruzado(p, ini, medio, fin):

    menor, i = p[medio], medio
    for x in range(medio, ini - 1, -1):
        if p[x] < menor:
            menor, i = p[x], x

    mayor, j = p[medio + 1], medio + 1
    for x in range(medio + 1, fin + 1):
        if p[x] > mayor:
            mayor, j = p[x], x

    return i, j

def determinar_mayor(p, ini_izq, ini_der, ini_cruzado, fin_izq, fin_der, fin_cruzado):
    ganancia_izq, ganancia_der, ganancia_cruzada = p[fin_izq] - p[ini_izq], p[fin_der] - p[ini_der], p[fin_cruzado] - p[ini_cruzado]
    if ganancia_izq >= ganancia_der and ganancia_izq >= ganancia_cruzada:
        return ini_izq, fin_izq
    if ganancia_der >= ganancia_izq and ganancia_der >= ganancia_cruzada:
        return ini_der, fin_der

    return ini_cruzado, fin_cruzado

def determinar_manual(p, ini, fin):
    mejor_ganancia_so_far, ini, fin = -float("inf"), ini, fin
    for i in range(ini, fin + 1):
        for j in range(ini, fin + 1):
            if i < j and p[j] - p[i] > mejor_ganancia_so_far:
                mejor_ganancia_so_far = p[j] - p[i]
                ini = i
                fin = j

    return ini, fin
# Grredy

"""
Implementar un algoritmo Greedy que busque aproximar la solución óptima al problema del mínimo Vertex Cover: dado un grafo, obtener el mínimo Vertex Cover del mismo. Indicar la complejidad del algoritmo implementado, dar un contraejemplo para el algoritmo implementado y justificar por qué el algoritmo implementado es un algoritmo greedy.

Complejidad:
O(V * (V + E))

Regla Greedy: Meto al Vertex Cover y su arista no está cubierta al vertice de mayor grado

Optimo Local: el vertice con mayor cantidad de vertices adyacentes no cubierto.

Optimo Global: mínimo vertex cover

Es greedy: sí, porque en cada iteración va siguiendo la regla de seleccionar el vertice no cubierto de mayor
grado. Esto se repite iterativamente hasta que todas las aristas estén cubiertas. Es fundamental remarcar que,
como es un algoritmo greedy, nunca se recalculan ni se modifican desiciones ya tomadas. 

Es optimo? No es optimo. Contraejemplo: el grafo

X - X - X
  \ X - X
"""
def vertex_greedy(grafo):
    vc = set()

    while hay_aristas(grafo):
        vertice_mas_ady = vertice_mayor_grado(grafo)
        eliminar_aristas_con_v(grafo, vertice_mas_ady)
        vc.add(vertice_mas_ady)

    return vc

def hay_aristas(grafo):
    for v in grafo:
        if len(grafo.adyacentes(v)) > 0:
            return True
    return False

def vertice_mayor_grado(grafo):
    grados = {v:0 for v in grafo}

    for v in grafo:
        grados[v] = len(grafo.adyacentes(v))

    mayor, grado_mayor = None, -float("inf")
    for v, grado in grados.items():
        if grado > grado_mayor:
            mayor, grado_mayor = v, grado

    return mayor

def eliminar_aristas_con_v(grafo, k):
    a_borrar = set()

    for v in grafo:
        for w in grafo.adyacentes(v):
            if (v == k or w == k) and ((v,w) not in a_borrar and (w, v) not in a_borrar):
                a_borrar.add((v, w))

    for arista in a_borrar:
        grafo.borrar_arista(arista[0], arista[1])

"""
El explorador Roberto se embarcó en una misión para encontrar el legendario Templo de los Vientos. En el vasto 
desierto, hay oasis donde puede recoger provisiones esenciales como agua y comida. Cada oasis tiene recursos 
limitados. Sin suficientes provisiones, Roberto no podrá cruzar el desierto. Sólo vamos a considerar el hecho de 
tener k cantidad de provisiones (no si son una cosa u otra). Implementar un algoritmo greedy que permita a Roberto 
llegar al templo con la menor cantidad de paradas posibles en los oasis. Indicar y justificar la complejidad del 
algoritmo. Justificar por qué es un algoritmo Greedy. ¿El algoritmo da siempre la solución óptima? Si lo hace, 
justificar, si no dar un contraejemplo. Datos que se reciben:

Una lista de n elementos que nos indica cuántas provisiones (en cantidad) se pueden conseguir en cada uno de los n 
oasis.
Una lista con las distancias del inicio de la travesía al primer oasis, del primero al segundo, del segundo al 
tercero, y así hasta el final de la travesía (la lista tiene n + 2 elementos).
La cantidad de provisiones iniciales de Roberto.
Una constante KM_PROVISION que indica cuántas provisiones se debe consumir para caminar un KM.

Optimo Local: parada con más proviciones al alcance.
Optimo Global: llegar al templo parando la menor cantidad de veces.
Regla Greedy: iterati
"""
KM_PROVISION = 2
def roberto(proviciones, distancias, iniciales):
    paradas, idx_parada_elegida, km_hechos = [], 0, 0
    lista_dist_sumadas = armar_distancias(distancias)

    while True:
        km_caminables = iniciales / KM_PROVISION
        if puede_llegar_al_final(lista_dist_sumadas[-1], km_hechos, km_caminables):
            break

        idx_parada_elegida, prov, delta_dist = parada_con_mas_proviciones_al_alzance(km_hechos, km_caminables, proviciones, lista_dist_sumadas)
        if idx_parada_elegida is None:
            return None

        iniciales += prov - (delta_dist * KM_PROVISION)
        km_hechos += delta_dist
        paradas.append(idx_parada_elegida)

    return paradas

def armar_distancias(distancias):
    l = [0 for _ in range(len(distancias))]
    l[0] = distancias[0]

    for i in range(1, len(distancias)):
        l[i] = distancias[i] + l[i - 1]

    return l

def puede_llegar_al_final(dist_fin, km_hechos, km_caminables):
    return km_hechos + km_caminables >= dist_fin

def parada_con_mas_proviciones_al_alzance(km_hechos, km_caminables, proviciones, lista_dist_sumadas):
    candidatos = []

    for x, dist in enumerate(lista_dist_sumadas):
        if dist <= km_hechos:
            continue
        if dist > km_hechos + km_caminables:
            break
        candidatos.append(x)

    if len(candidatos) == 0: return None, None, None
    mejor, prov = None, -float("inf")
    for c in candidatos:
        if proviciones[c] > prov:
            mejor, prov = c, proviciones[c]

    return mejor, prov, lista_dist_sumadas[mejor + 1] - km_hechos

"""
Dada una expresión representada por una cadena con aperturas y cierres de paréntesis, es sencillo implementar un algoritmo que, utilizando una pila, determine si la expresión se encuentra balanceada, o no (esto es un algoritmo sencillo de la materia anterior). Por ejemplo, la secuencia ()(), se encuentra balanceada, así como (()) también lo está, pero ((), no lo está, ni )()(. Implementar un algoritmo greedy que reciba una cadena y determine el largo del prefijo balanceado más largo (es decir, el largo de la subsecuencia balanceada más larga que sí o sí comienza en el inicio de la cadena). Indicar y justificar la complejidad del algoritmo. Indicar por qué se trata, en efecto, de un algoritmo greedy. El algoritmo, ¿es óptimo? si lo es, justificar brevemente, sino dar un contraejemplo.
Ejemplo: para ()())(())()((), la respuesta es 4.

Regla greedy: ir sumando al largo mientras la cantidad de parentesis abiertos sea mayor o igual a 0
"""
def contar(cadena):
    i, cant_abierta, mejor = 0, 0, 0

    while cant_abierta >= 0 and i < len(cadena):
        if cadena[i] == '(':
            cant_abierta += 1
        
        if cadena[i] == ')':
            cant_abierta -= 1
        
        i += 1

        if cant_abierta == 0:
            mejor = i
        
    return mejor


"""Imaginá que estamos organizando un torneo de guardias en un castillo. El castillo tiene un suelo dividido en
una cuadrícula de tamaño n x m, y cada celda puede estar ocupada por un guardia o estar vacía. Los guardias tienen 
la habilidad de vigilar todas las celdas adyacentes a su posición, incluidas las diagonales, es decir, pueden ver 
las celdas vecinas que están justo al lado, arriba, abajo, a la izquierda, a la derecha o en las esquinas.
Se nos pide colocar la mayor cantidad posible de guardias en el castillo sin que ninguno pueda vigilar a otro. 
Esto significa que no podemos colocar dos guardias en celdas adyacentes, ya que estarían vigilándose mutuamente.

Implementar un algoritmo greedy que permita colocar el mayor número posible de guardias en el castillo sin que se 
vigilen entre sí. Indicar y justificar la complejidad del algoritmo. Indicar por qué se trata, en efecto, de un 
algoritmo greedy. El algorimto, ¿es óptimo? si lo es, justificar brevemente, sino dar un contraejemplo.

Regla Greedy: colocar vigilante en celdas con menor cantidad de adyacencias y que no estén vigiladas.
Optimo Local: que el guardia cubra la menor cantidad de lugares posibles
Optimo Global: maximizar la cantidad de vigilantes.
¿Es Greedy? Sí. Porque se sigue una regla simple (siempre seleccionar al guardia con menos adyacentes no
cubierto). Esta regla se repite iterativamente sin cambiar los resultados previos ya elegidos hasta aproximar
el óptimo global.
¿Es Optimo? Si, porque iterativamente se seleccionan las celdas que están presentes en la solución óptima,
empezando primero por las esquinas y siguiendo luego por las de menor cantidad de adyacencias. Esto hace
que la cantidad de guardias seleccionados siempre sea la máxima.
Complejidad: O((n*m)^2)
"""
def colocar_vigilantes(suelo):
    # Suelo -> True si celda es vigilada o False si no.
    while not esten_todas_vigiladas(suelo):
        i, j = celda_menos_ady(suelo)
        esta_siendo_vigilada, _ = esta_vigilada(suelo, i, j)
        if not esta_siendo_vigilada:
            suelo[i][j] = True

def esten_todas_vigiladas(suelo):
    for i in range(len(suelo)):
        for j in range(len(suelo[0])):
            esta_siendo_vigilada, _ = esta_vigilada(suelo, i, j)

            if not esta_siendo_vigilada:
                return False
            
    return True

def celda_menos_ady(suelo):
    i_cand, j_cand, adyacentes = None, None, float("inf")
    for i in range(len(suelo)):
        for j in range(len(suelo[0])):
            esta_siendo_vigilada, adys = esta_vigilada(suelo, i, j)
            if not esta_siendo_vigilada and adys < adyacentes:
                i_cand, j_cand, adyacentes = i, j, adys
    return i_cand, j_cand

def esta_vigilada(suelo, i, j):
    cant_ady = 0
    for f in range(max(0, i - 1), min(len(suelo), i + 2)):
        for c in range(max(0, j - 1), min(len(suelo[0]), j + 2)):
            cant_ady += 1
            if suelo[f][c]:
                return True, cant_ady
            
    return False, cant_ady - 1 # saco la celda misma (i, j)

# BT

"""
Implementar un algoritmo que, dado un grafo no dirigido, obtenga el clique de mayor tamaño dentro del mismo (utilizando backtracking).
"""
def mayor_clique(grafo):
    verts_clique = _mayor_clique(grafo, grafo.obtener_vertices(), 0, set(), set())
    clique = Grafo(es_dirigido=False, vertices=verts_clique)
    for v in verts_clique:
        for w in verts_clique:
            if v != w and not clique.estan_unidos(v,w):
                clique.agregar_arista(v,w,1)
    return clique
    

def _mayor_clique(grafo, verts, i, parcial, mejor):
    if i == len(verts):
        if len(parcial) > len(mejor): return parcial.copy()
        return mejor

    if len(parcial) + len(verts) - i <= len(mejor):
        return mejor

    w = verts[i]
    for v in parcial:
        if not grafo.estan_unidos(v, w):
            return _mayor_clique(grafo, verts, i + 1, parcial, mejor)

    sin_w = _mayor_clique(grafo, verts, i + 1, parcial, mejor)
    parcial.add(w)
    con_w = _mayor_clique(grafo, verts, i + 1, parcial, sin_w)
    parcial.remove(w)
    return con_w

"""
Recordamos el problema de Interval Scheduling: Dado un conjunto de charlas a dar, con un horario de inicio y fin cada una, determinar la máxima cantidad de charlas a dar de tal forma que no haya solapamiento de horarios entre ninguna de las elegidas (devolviendo las charlas que logran esto). Resolver el problema de Interval Scheduling utilizando backtracking.
"""
def sched_bt(charlas: list[tuple[int, int]]):
    return _sched_bt(charlas, 0, set(), set())

def _sched_bt(charlas, i, parcial, mejor):
    if i == len(charlas):
        if len(parcial) > len(mejor): return parcial.copy()
        return mejor

    if len(parcial) + len(charlas) - i < len(mejor):
        return mejor

    charla = charlas[i]
    for elegidas in parcial:
        if not son_compatibles(charla, elegidas):
            return _sched_bt(charlas, i + 1, parcial, mejor)

    sin_charla = _sched_bt(charlas, i + 1, parcial, mejor)
    parcial.add(charla)
    con_charla = _sched_bt(charlas, i + 1, parcial, sin_charla)
    parcial.remove(charla)
    return con_charla

def son_compatibles(charla, elegida):
    return charla[1] < elegida[0] or elegida[1] < charla[0]

"""
El problema conocido como Feedback Edge Set (FES) (cómo problema de optimización) indica: Dado un grafo dirigido, obtener la menor cantidad de aristas a eliminar de dicho grafo de tal manera que el grafo quede acíclico.

Implementar un algoritmo que, por backtracking, resuelva el problema. Podés considerar que existe una función tiene_ciclo(grafo, vértices) que devuelve true si el grafo tiene algún ciclo en la componente débilmente conexa definida por los vértices pasados por parámetro, y también la función componentes_debilmente_conexas(grafo, vertices) que devuelve una lista de listas, cada una con una componente débilmente conexa del grafo entre los vértices definidos por parámetro.
"""
def fes(grafo):
    aristas_problematicas = aristas(grafo)
    if len(aristas_problematicas) == 0: return []
    return _fes(grafo, 0, set(), set(aristas_problematicas), aristas_problematicas)

def _fes(grafo, i, parcial, mejor, aristas_problematicas):
    if i == len(aristas_problematicas):
        if es_aciclico(grafo, aristas_problematicas) and len(parcial) < len(mejor): return parcial.copy()
        return mejor

    if len(parcial) >= len(mejor):
        return mejor

    v, w = aristas_problematicas[i]

    sin_e = _fes(grafo, i + 1, parcial, mejor)
    parcial.add((v,w))
    grafo.quitar_arista(v,w)

    con_w = _fes(grafo, i + 1, parcial, sin_e)

    parcial.remove((v,w))
    grafo.agregar_arista(v,w,1)
    return con_w

def aristas(grafo):
    lista_comps = componentes_debilmente_conexas(grafo, grafo.obtener_vertices())
    arist = []

    for componente in lista_comps:
        if tiene_ciclo(grafo, componente):
            for v in componente:
                for w in grafo.adyacentes(v):
                    if w in componente:
                        arist.append((v,w))

    return arist

def es_aciclico(grafo, aristas_problematicas):
    verts = [v for v in aristas_problematicas]

    for comp in componentes_debilmente_conexas(grafo, verts):
        if tiene_ciclo(grafo, comp):
            return False

    return True

"""
Un PathSelection de un grafo dirigido G y un conjunto de caminos P1 , P2 , ..., Pc , es un subconjunto de dichos
caminos tal que ninguno de ellos compartan ningún nodo entre sí. Implementar un algoritmo que dado obtenga el 
PathSelection más grande posible de un Grafo y un conjunto de caminos dado. Obviamente, implementarlo con un 
algoritmo por bactracking (si te sale hacerlo polinomial con otra técnica, te aseguramos el 10 en la materia, pero 
no te prometemos darte nada del millón de dólares).
"""
def path_selection(grafo, pc):
    # subconjunto de camino
    ps = path_selection_rec(grafo, list(pc), [], set(), set(), 0)
    return ps

def path_selection_rec(grafo, caminos, parcial, mejor, verts_usados, i):
    if i == len(caminos):
        if len(parcial) > len(mejor): return parcial.copy()
        return mejor

    if len(parcial) + len(caminos) - i <= len(mejor):
        return mejor

    camino_actual = caminos[i]
    for v in camino_actual:
        if v in verts_usados:
            return path_selection_rec(grafo, caminos, parcial, mejor, verts_usados, i + 1)

    no_pongo_camino = path_selection_rec(grafo, caminos, parcial, mejor, verts_usados, i + 1)
    parcial.append(camino_actual)
    verts_usados.update(camino_actual)

    pongo_camino = path_selection_rec(grafo, caminos, parcial, no_pongo_camino, verts_usados, i + 1)

    parcial.remove(camino_actual)
    verts_usados.difference_update(camino_actual)

    return pongo_camino

# PD

"""
Implementar un algoritmo que, por programación dinámica, dado un grafo no dirigido y pesado, dos vértices s y t, y 
un número k, determine el costo del camino mínimo entre s y t que utilice exactamente k aristas. El camino puede 
repetir vértices (es decir, el camino puede no ser simple). También escribir el algoritmo que permita reconstruir 
la solución. Indicar y justificar la complejidad del algoritmo implementado (el de programación dinámica, y 
también el de la reconstrucción).
"""
# OPT[v][e] = min(PesoArista(v, ady) + OPT[ady][e - 1]) para todo ady adyacente a 'v'
# Distancia desde 's' a 'v' usando 'e' aristas.
# Casos base OPT[s][0] = 0
def camino(grafo, s, t, k):
    opt = [[float("inf") for _ in range(k + 1)] for _ in range(len(grafo) + 1) ]
    dicc_vert_num = {v: i for i, v in enumerate(grafo)}
    opt[dicc_vert_num[s]][0] = 0

    for e in range(1, k + 1):
        for v in grafo:
            for w in grafo.adyacentes(v):    
                opt[dicc_vert_num[v]][e] = min(opt[dicc_vert_num[v]][e], grafo.peso_arista(v, w) + opt[dicc_vert_num[w]][e - 1])

    return opt[dicc_vert_num[t]][-1]

def reconstruir_min(opt, grafo, s, t, k, dicc):
    vertices = []

    if opt[dicc[t]][k] == float("inf"):
        return vertices 

    v_actual = t
    while k > 0:
        for w in grafo.adyacentes(v_actual):
            if grafo.peso_arista(v_actual, w) + opt[dicc[w]][k - 1] == opt[dicc[v_actual]][k]:
                vertices.append(v_actual)
                v_actual = w
                k -= 1
                break

    vertices.append(s)
    return vertices[::-1]


"""
El papá de Pepe le dió n monedas para repartir entre él y su hermanito. El padre puso las monedas formando una 
única fila. Cada moneda tiene con diferente valor vi . El padre de Pepe le dice que primero debe elegir una para 
él, y que sólo puede elegir la primera o la última de la fila. Luego, debe elegir una para su hermano menor 
siguiendo la misma regla, luego otra para él, y así. Implementar un algoritmo que, utilizando programación dinámica, 
obtenga el valor máximo que pueda quedarse Pepe dadas estas condiciones (asumamos que usará parte de sus ganancias 
para comprarle un chocolate a su hermano).
"""
# OPT[i][j] = max(F[i] + (total(i + 1, j) - OPT[i + 1][j]), F[j] + (total(i, j - 1) - OPT[i][j - 1]))
# total(i, j) = S[j] - S[i] suma entre i y j
# S[k] = S[k - 1] + F[k - 1], S[0] = 0
def monedas(F):
    opt = [[0 for _ in range(len(F))] for _ in range(len(F))]
    s = [0 for _ in range(len(F) + 1)]
    for k in range(len(F) + 1):
        s[i] = s[k - 1] + F[k - 1]

    for w in range(len(F)):
        for i in range(len(F) - w):
            j = i + w
            opt[i][j] = max(F[i] + (total(s, i + 1, j) - opt[i + 1][j]),
                            F[j] + (total(s, i, j - 1) - opt[i][j - 1]))

    return opt[0][-1]

def total(S, i, j):
    return S[j + 1] - S[i]



"""
Queremos determinar si un texto ininteligible, sin espacios, es en realidad un texto de un idioma, al que se le borraron los espacios (por ejemplo, "holaquehaces"). Contamos con un conjunto de las k palabras (muy cortas) del idioma en cuestión. Implementar un algoritmo que, utilizando programación dinámica, reciba el texto, y el conjunto de palabras del idioma, y determine si, en efecto, se trata de un texto del idioma, sin los espacios. Por ejemplo, para "argentinacampeon" debe devolver true, mientras que para "awanteboke" debe devolver false. La resolución de este ejercicio puede ser similar a la resolución del TP2 (curso regular)/Parte II (cursos anual y asincrónico). El ejercicio puede resolverse incluso de una forma mejor (que a algunos puede resultarles más simple).

OPT[i] = OPT[j] and cadena[j:i] in dicc, for j in range(i)

Sea 'n' el largo de la cadena -> O(n^2)
"""
def es_frase(cadena, diccionario):
    opt = [False for _ in range(len(cadena) + 1)]
    opt[0] = True

    for i in range(1, len(cadena) + 1):
        for j in range(i):
            if opt[j] and cadena[j:i] in diccionario:
                opt[i] = True

    return opt[-1]

"""
Se tiene una matriz de n × m casilleros, en la cual empezamos en la posición (0, 0) (arriba a la izquierda) y 
queremos llegar a la posición (n − 1, m − 1) (abajo a la derecha), pero solamente nos podemos mover hacia abajo 
o hacia la derecha, y comenzamos con una vida inicial V . Cada casillero puede estar vacío, o tener una trampa. 
En los casilleros que hay trampas se nos reduce la vida en una cantidad Ti conocida (dependiente de cada casillero). 
Diseñar un algoritmo de programación dinámica que dados todos los datos necesarios, permita determinar la cantidad 
de vida máxima con la que podemos llegar a (n − 1, m − 1). Implementar también una forma de poder reconstruir dicho 
camino. Indicar la complejidad del algoritmo propuesto, en tiempo y espacio.

OPT[i][j] = V_{i,j} + min(OPT[i - 1][j], OPT[i][j - 1])
"""
def minimizar_danio(matriz, V):
    opt = [[0 for _ in range(len(matriz[0]))] for _ in range(len(matriz))]
    opt[0][0] = matriz[0][0]

    for i in range(1, len(matriz)):
        opt[i][0] = matriz[i][0] + opt[i - 1][0]

    for j in range(1, len(matriz[0])):
        opt[0][j] = matriz[0][j] + opt[0][j - 1]

    for i in range(1, len(matriz)):
        for j in range(1, len(matriz[0])):
            opt[i][j] = matriz[i][j] + min(opt[i - 1][j], opt[i][j - 1])

    return V - opt[-1][-1]

def reconstruir_danio(opt, i, j):
    camino = []

    while (i, j) != (0, 0):
        camino.append((i, j))
        if i == 0:
            j -= 1

        elif j == 0:
            i -= 1

        else:
            if opt[i - 1][j] < opt[i][j - 1]:
                i -= 1

            else:
                j -= 1

    camino.append((0, 0))
    return camino[::-1]

"""
Tenemos un grafo representado con una matriz de adyacencia A. Dicha matriz tiene únicamente unos y ceros (según si dos vértices son adyacentes, o no). Implementar un algoritmo de división y conquista que, dada la matriz A y un valor k, devuelva la cantidad de caminos de longitud k que hay en el grafo correspondiente. Analizar y justificar detalladamente la complejidad del algoritmo implementado. Tener mucho cuidado al analizar la complejidad; es probable que no puedas aplicar el teorema maestro. En dicho caso, como parte del análisis de la complejidad, explicar por qué no es aplicable el teorema (nuevamente, es probable que no puedas aplicarlo). Recomendamos recordar que: 
A
m
[
i
]
[
j
]
A 
m
 [i][j] nos dice la cantidad de caminos de longitud m que hay entre i y j.
Que la multiplicación de matrices se puede considerar como una operación que consume O nlog2 7 , siendo n la dimensión de la matriz (cuadrada). Si bien este algoritmo es de división y conquista, no se pide ni es de interés que implementen nada al respecto de esto. Suponé que está disponible la función multiplicar_matrices(A, B).

# Complejidad: O(n^{log_2(7)} * log(k))
Ya que hay log(k) llamadas recursivas, en las cuales se hace un operacion de costo O(n^{log_2(7)}). A
su vez, en cantidad_caminos y identidad hay dos O(n^2), pero se desprecian al lado del costo de
O(n^{log_2(7)} * log(k)).
"""
def cantidad_caminos(matriz, k):
    ak = potenciar(matriz, k)
    caminos = 0
    for i in range(len(ak)):
        for j in range(len(ak[0])):
            caminos += matriz[i][j]

    return caminos

def potenciar(matriz, k):
    if k == 0:
        return identidad(len(matriz))

    if k == 1:
        return k

    ak2 = potenciar(matriz, k // 2)
    multiplicada = multiplicar_matrices(ak2, ak2)
    
    if k % 2 == 0:
        return multiplicada
    
    return multiplicar_matrices(multiplicada, matriz)

def identidad(n):
    id = [[0 for _ in range(n)] for _ in range(n)]

    for i in range(n):
        for j in range(n):
            if i == j:
                id[i][j] = 1

    return id

"""
Supongamos que contamos con un árbol binario completo. Cada nodo del árbol tiene un valor xi . Todos los xi son valores diferentes. Definimos que un nodo v es mínimo local del árbol si su valor es menor al valor de los nodos a los que se conecta (es decir, los hijos que tenga y su padre, si tiene). Implementar un algoritmo por división y conquista que obtenga algún mínimo local del árbol en O(log n). Justificar apropiadamente la complejidad del algoritmo implementado.
Considerar que el árbol tiene en su estructura el nombre del nodo, su valor, y las referencias a sus hijos izquierdo y derecho.

Ecuación de Recurrencia: T(n) = T(n/2) + O(1)
Complejidad: el teorema maestro nos dice que ante una ecuación de recurrencia de la forma:

T(n) = A T(n/B) + O(n^c)

A: cantidad de llamados recursivos (A = 1)
B: proporción con la cual se realiza la llamada recursiva (B = 2).
C: costo de partir y juntar (C = 0).

Se tiene que:
Si log_B(A) < C -> O(n^c)
Si log_B(A) = C -> O(n^c log(n))
Si log_B(A) > C -> O(n^{log_B(A)})

En este caso,
log_B(A) < C <--> log_2(1) = 0 <--> 0 = 0

Por lo tanto, la complejidad es:
T(n) = O(n^c log(n)) = O(n^0 log(n)) = O(log n)
"""
class Arbol:
    def __init__(self, izquierda: Arbol, derecha: Arbol, value: int):
        self.izq = izquierda
        self.der = derecha
        self.valor = value

def minimo_arbol(arbol: Arbol):
    return _minimo_arbol(arbol, float("inf"))

def _minimo_arbol(arbol: Arbol, padre: int):
    if arbol.izq is None:
        if arbol.valor < padre:
            return arbol
        return None

    if arbol.der is None:
        if arbol.valor < padre:
            return arbol
        return None
        
    if (arbol.izq is not None and arbol.valor < arbol.izq.valor and arbol.valor < padre) and (arbol.der is not None and arbol.valor < arbol.der.valor and arbol.valor < padre):
        return arbol

    if arbol.izq.valor < arbol.der.valor:
        return _minimo_arbol(arbol.izq, arbol.valor)

    return _minimo_arbol(arbol.der, arbol.valor)

"""
Todos los años la asociación de Tiro con Arco profesional realiza una preclasificación de los n jugadores que terminaron en las mejores posiciones del ranking para un evento exclusivo. En la tarjeta de invitación quieren adjuntar el número de posición en la que está actualmente y a cuántos rivales invitados logró superar en el ranking, en comparación al ranking del año pasado. Contamos con un listado que tiene el nombre del jugador y la posición del ranking del año pasado ordenado por el ranking actual. Implementar un algoritmo que dada la lista mencionada, devuelva (por ejemplo, en un diccionario) a cuántos rivales ha superado cada uno de los invitados. Para realizar esto de forma eficiente, recomendamos utilizar División y Conquista.

Ejemplo: LISTA: [(A, 3), (B, 4), (C, 2), (D, 8), (E, 6), (F, 5)]. Se puede ver que el jugador A pasó del 3er lugar al 1er lugar, superando al jugador C. El jugador B llegó al segundo lugar y superó al jugador C. El jugador C no logró superar a ninguno de los invitados (si bien se encuentra en la tercera posición, ya tenía el año anterior mejor clasificación que el resto de invitados, por tanto no logró superar a ninguno), etc. 

T(n) = 2 T(n/2) + O(n) <--> T(n) = O(n log n)
"""
def ranking(lista):
    rank = {}
    for tupla in lista:
        rank[tupla[0]] = 0

    _, _ = _ranking(lista, rank)
    return rank

def _ranking(lista, rank):
    if len(lista) < 2:
        return lista, 0

    n = len(lista) // 2
    izq_ordenado, inv_izq = _ranking(lista[:n], rank)
    der_ordenado, inv_der = _ranking(lista[n:], rank)
    ordenado, inv_combinado = combinar(izq_ordenado, der_ordenado, rank)

    return ordenado, inv_izq + inv_der + inv_combinado

def combinar(izq, der, rank):
    i, j, inversiones, ordenado = 0, 0, 0, []

    while i < len(izq) and j < len(der):
        if izq[i][1] < der[j][1]:
            ordenado.append(izq[i])
            i += 1

        else:
            for tupla in izq[i:]:
                rank[tupla[0]] += 1
            ordenado.append(der[j])
            j += 1
            inversiones += len(izq) - i

    ordenado.extend(izq[i:])
    ordenado.extend(der[j:])

    return ordenado, inversiones

"""
Contamos con una lista de n coordenadas satelitales (latitud-longitud) que conforman un polígono convexo, ordenadas en sentido antihorario. Queremos mostrar toda el área interior del polígono con el mayor tamaño posible en nuestra pantalla rectangular de la computadora. El programa que muestra el mapa acepta como parámetros 2 coordenadas para construir el rectángulo a mostrar: los correspondientes a los límites inferior izquierdo y superior derecho, tal que toda la imagen quede dentro de los límites. Implementar un algoritmo que resuelva el problema con complejidad O(log n). Justificar adecuadamente la complejidad del algoritmo implementado.
"""
def puntos_poligono(poligono: list[tuple[int, int]]):
    x_m, y_m = pico_minimo(poligono, 0, len(poligono) - 1, 0), pico_minimo(poligono, 0, len(poligono) - 1, 1)
    x_M, y_M = pico_maximo(poligono, 0, len(poligono) - 1, 0), pico_maximo(poligono, 0, len(poligono) - 1, 1)
    return (x_m, y_m), (x_M, y_M)

def pico_minimo(arr, ini, fin, coord):
    if fin == ini:
        return arr[ini]

    medio = (ini + fin) // 2

    if medio - 1 >= 0 and medio + 1 <= len(arr) - 1 and arr[medio - 1][coord] > arr[medio][coord] and arr[medio + 1][coord] > arr[medio][coord]:
        return arr[medio]

    if medio - 1 >= 0 and medio + 1 <= len(arr) - 1 and arr[medio - 1][coord] < arr[medio][coord] and arr[medio + 1][coord] > arr[medio][coord]:
        return pico_minimo(arr, ini, medio, coord)

    return pico_minimo(arr, medio + 1, fin, coord)

def pico_maximo(arr, ini, fin, coord):
    if fin == ini:
        return arr[ini]

    medio = (ini + fin) // 2

    if medio - 1 >= 0 and medio + 1 <= len(arr) - 1 and arr[medio - 1][coord] < arr[medio][coord] and arr[medio + 1][coord] < arr[medio][coord]:
        return arr[medio]

    if medio - 1 >= 0 and medio + 1 <= len(arr) - 1 and arr[medio - 1][coord] > arr[medio][coord] and arr[medio + 1][coord] < arr[medio][coord]:
        return pico_maximo(arr, ini, medio, coord)

    return pico_maximo(arr, medio + 1, fin, coord)

"""
El famoso ladrón Francesco Rizzoli (hermano del “árbitro” de la final del 2014), ha decidido hacer un atraco a un laboratorio farmacéutico. Allí puede robarse diferentes fármacos que se están estudiando (en formato líquido). Tiene un catálogo del valor de cada fármaco, que puede vender en el mercado negro. De cada fármaco hay una diferente cantidad disponible (medible en ml). Rizzoli sólo tiene posibilidad en su equipo de llevarse como máximo L ml en fármacos. Lo bueno es que sabe que puede fraccionar y poner proporciones de los fármacos; y en ese caso lo vendería en su valor proporcional.
Implementar un algoritmo greedy que obtenga los fármacos (y cantidades) que Rizzoli debe robarse para obtener la máxima ganancia posible (el algoritmo debe ser óptimo, en esta familia no se aceptan los robos a medias). Justificar por qué el algoritmo propuesto es Greedy y por qué es, en efecto, óptimo. Indicar y justificar la complejidad del algoritmo implementado.

Optimo local: seleccionar la mayor cantidad posible del medicamento con mayor ratio precio/cantidad.
Optimo global: obtener la ganancia máxima de medicamentos robables.
Complejidad: O(n log n) por ordenamiento, sineod 'n' la cantidad de medicamentos.
Es greedy: sí, ya que sigue la simple regla de robar la mayor cantidad del remedio con mayor ratio
precio/cantidad. Esto se lleva a cabo iterativamente, alzanzando el óptimo global y sin modificar
ni reconsiderar desiciones tomadas anteriormente.
Es optimo? Sí, porque estamos incluyendo en la solución únicamente a aquellos medicamentos los cuales
siempre van a formar parte de la solución óptima.
"""
def robo(informacion: list[str, int, int], L: int):
    # informacion = (nombre, precio, cantidad)
    informacion = sorted(informacion, key=lambda x: x[1]/x[2], reverse=True)
    robados, i = [], 0

    while L > 0 and i < len(informacion):
        nombre, _, cantidad = informacion[i]

        if L >= cantidad:
            robados.append((nombre, cantidad))
            L -= cantidad

        else:
            robados.append((nombre, L))
            break

        i += 1

    return robados

"""
Dado un grafo sin ciclos (un bosque, el cual es necesariamente bipartito), implementar un algoritmo greedy que obtenga el matching máximo. Es decir, el subconjunto máximo de aristas tal que ninguna arista comparta vértice entre sí.
Indicar y justificar la complejidad del algoritmo. El análisis de la complejidad debe estar completo. Justificar por qué es un algoritmo Greedy. ¿El algoritmo da siempre la solución óptima? Si lo hace, justificar, si no dar un contraejemplo.
"""
def matching(grafo):
    aristas = obtener_aristas(grafo)
    aristas = ordenar_por_grado_vertices_menor_a_mayor(grafo, aristas)
    vertices_usados = set()
    max_match = set()

    for edge in aristas:
        v, w = edge

        if v in vertices_usados or w in vertices_usados: continue
        max_match.add(edge)
        vertices_usados.add(v)
        vertices_usados.add(w)

    return max_match

def obtener_aristas(grafo):
    edges = set()

    for v in grafo:
        for w in grafo.adyacentes(v):
            if (w, v) not in edges:
                edges.add((v, w))

    return edges

def ordenar_por_grado_vertices_menor_a_mayor(grafo, aristas):
    # Asumo que existe (es valido)
    pass

"""
Tati empezó a trabajar en un laboratorio químico, donde trabaja con compuestos que se vaporizan o subliman muy rápidamente, por lo que suelen estar almacenados en congeladores. ¿El problema? Su predecesora, Nerea, tenía un único trabajo y lo hizo mal: en vez de almacenar todos los compuestos en un único congelador, guardó cada compuesto en un congelador por separado. La empresa no puede sostener un costo tan elevado, y deben deshacerse de todos los congeladores (salvo 1). Esto se resuelve tan simple como pasar todos los compuestos a un único congelador, pero desde el momento que uno de estos se abre, se empieza a perder contenido de los compuestos que lleva dentro porque se vuelven gas, y desean minimizar las pérdidas que esto produzca. Lo que se puede hacer es, en una unidad de tiempo, abrir dos congeladores A y B, y mover todo lo que haya en el congelador A al B. Se perderá en el medio el equivalente de lo que pierde cada componente por unidad de tiempo (dato conocido para cada uno). Se puede seleccionar cualquier par de congeladores para hacer lo antes mencionado. Ejemplo: si tengo el congelador A con el compuesto c1 que pierde 5 por unidad de tiempo, y el congelador B con el compuesto c2 que pierde 3 por unidad de tiempo, mover lo del congelado A al B nos implica una pérdida de 5 + 3 = 8. Si ahora movemos lo que hay en el congelador B al congelador C (que tiene los componentes c3 , c4 y c5 con pérdidas de 7, 4 y 1 respectivamente), el costo de ese movimiento será 5 + 3 + 7 + 4 + 1 = 20, lo cual se suma, obviamente, a cualquier otra pérdida anterior antes incurrida.
Implementar un algoritmo greedy que obtenga el mínimo de pérdida que se puede lograr para terminar con un único congelador. A fines del parcial no es necesario indicar cómo es este proceso, sólo el valor final. Indicar y justificar la complejidad del algoritmo. Justificar por qué el algoritmo implementado es, en efecto, un algoritmo greedy. ¿Es el algoritmo implementado óptimo? Si es, dar una breve explicación, si no lo es dar un contraejemplo.
"""
def minimizar_perdidas(congeladores: list[list[int]]) -> int:
    # congeladores = [[perdida_por_tiempo_1, ..., perdida_por_tiempo_n]]
    if len(congeladores) < 2:
        return 0

    perdidas = [sum(congelador) for congelador in congeladores]

    perdida_minima = 0
    min_heap = Heap(perdidas, key=min)

    while len(min_heap) > 1:
        abierto_1 = min_heap.desencolar()
        abierto_2 = min_heap.desencolar()

        perdida_minima += abierto_1 + abierto_2

        min_heap.encolar(abierto_1 + abierto_2)

    return perdida_minima

"""
Implementar un algoritmo greedy que permita obtener el mínimo del problema del viajante: dado un Grafo pesado G y un vértice de inicio v, obtener el camino de menor costo que lleve a un viajante desde v hacia cada uno de los vértices del grafo, pasando por cada uno de ellos una única vez, y volviendo nuevamente al origen. Se puede asumir que el grafo es completo. Indicar y justificar la complejidad del algoritmo implementado.
¿El algoritmo obtiene siempre la solución óptima? Si es así, justificar detalladamente, sino dar un contraejemplo. Indicar y justificar la complejidad del algoritmo implementado. Justificar por qué se trata de un algoritmo greedy.

Regla Greedy: al desplazarme de un vertice a otro, elegir la arista de menor peso no usada.
Optimo local: ir a arista menos pesada no usada.
Optimo Global: conseguir el camino que pase por todos los vertices una vez y tenga menor suma.
Es Greedy? Sí
Es optimo?

Complejidad: O(V^2)
"""
def viajante(grafo, inicio):
    vertices_usados = set()
    vertices_usados.add(inicio)

    ultimo_vertice = inicio
    camino = []

    while len(vertices_usados) < len(grafo):
        arista_menor_peso = obtener_arista_menor_peso(grafo, vertices_usados, ultimo_vertice)
        camino.append(arista_menor_peso)
        vertices_usados.add(arista_menor_peso[1])
        ultimo_vertice = arista_menor_peso[1]

    camino.append((ultimo_vertice, inicio))
    return camino[::-1]

def obtener_arista_menor_peso(grafo, vertices_usados, ultimo_vertice):
    edge, weight = None, float("inf")

    for w in grafo.adyacentes(ultimo_vertice):
        if w not in vertices_usados and grafo.peso_arista(ultimo_vertice, w) < weight:
            edge, weight = (ultimo_vertice, w), grafo.peso_arista(ultimo_vertice, w)

    vertices_usados.add(edge[1])
    return edge

"""
Resolver, utilizando backtracking, el problema de la mochila con cantidades mínimas. Este tiene el mismo planteo al original pero además cuenta con un parámetro K, donde además de las condiciones impuestas para el problema original, se deben utilizar al menos K elementos. Es decir, el planteo completo es: Dados n elementos de valores v1 , v2 , ..., vn con pesos p1 , p2 , ..., pn , y valores W y K, encontrar el subconjunto de al menos K elementos, cuya suma de valor sea máxima y cuyo peso no exceda el valor de W .
"""
def mochi_con_cantidades(elementos: list[tuple[int, int]], K, W):
    # elementos = [(valor, peso), ...]
    return _mochi_con_cantidades(elementos, K, W, set(), None, 0)

def _mochi_con_cantidades(elementos, K, W, parcial, mejor, i):
    if i == len(elementos):
        if len(parcial) >= K and (mejor is None or valor(mejor) < valor(parcial)): return parcial.copy()
        return mejor

    elemento = elementos[i]
    if peso(parcial) + elemento[1] > W:
        return _mochi_con_cantidades(elementos, K, W, parcial, mejor, i + 1)

    if mejor is not None and valor(parcial) + valor_restante(i, elementos) <= valor(mejor):
        return mejor

    if len(parcial) + len(elementos) - i < K:
        return mejor

    sin_elemento = _mochi_con_cantidades(elementos, K, W, parcial, mejor, i + 1)
    parcial.add(elemento)
    con_elemento = _mochi_con_cantidades(elementos, K, W, parcial, sin_elemento, i + 1)
    parcial.remove(elemento)

    return con_elemento

def valor_restante(i, elementos):
    v = 0

    for elemento in elementos[i:]:
        v += elemento[0]

    return v

def valor(parcial):
    v = 0

    for elemento in parcial:
        v += elemento[0]

    return v

def peso(parcial):
    p = 0

    for elemento in parcial:
        p += elemento[1]

    return p

"""
Implementar un algoritmo que reciba un Grafo y un número k y devuelva un dominating set de dicho grafo de a lo sumo k vértices (si existe).
"""
def dom_set_k(grafo, k):
    return _dom_set_k(grafo, k, set(), set(), 0, grafo.obtener_vertices())

def _dom_set_k(grafo, k, parcial, mejor, i, verts):
    if i == len(verts):
        if es_dominating_set(grafo, mejor): return mejor
        if es_dominating_set(grafo, parcial): return parcial.copy()
        return None

    if len(parcial) > k:
        return mejor

    v = verts[i]

    no_pongo = _dom_set_k(grafo, k, parcial, mejor, i + 1, verts)

    parcial.add(v)
    pongo = _dom_set_k(grafo, k, parcial, no_pongo, i + 1, verts)
    parcial.remove(v)

    return pongo

def esta_siendo_dominado(v, grafo, parcial):
    for w in parcial:
        if v == w or grafo.estan_unidos(v, w):
            return True

    return False

def es_dominating_set(grafo, dominados):
    adyacentes = set()

    for v in dominados:
        for w in grafo.adyacentes(v):
            adyacentes.add(w)

    return len(grafo) == len(dominados | adyacentes)

"""
Implementar un algoritmo que, utilizando backtracking, resuelva el problema del cambio (obtener la forma de dar cambio en la mínima cantidad de monedas) con una nueva restricción: no se tiene una cantidad indefinida de cada moneda, sino una cantidad específica (y esto hace que pueda no haber solución). Suponer que la función a invocar es cambio(n, monedas, cantidad_x_monedas), donde n sea el valor a devolver en cambio, monedas sea una lista ordenada de los valores de las monedas, y cantidad_x_monedas un diccionario.
"""
def cambio(n, monedas, cantidad_x_monedas):
    return _cambio(n, sorted(monedas, reverse=True), cantidad_x_monedas, [], None, 0, 0)

def _cambio(n, monedas, cantidad_x_monedas, parcial, mejor, i, cambio_dado):
    if i == len(monedas) and n != cambio_dado:
        return mejor

    if n == cambio_dado:
        if len(parcial) < len(mejor): return parcial.copy()
        return mejor

    if cantidad_x_monedas[monedas[i]] <= 0:
        return _cambio(n, monedas, cantidad_x_monedas, parcial, mejor, i + 1, cambio_dado)

    if monedas[i] + cambio_dado > n:
        return _cambio(n, monedas, cantidad_x_monedas, parcial, mejor, i + 1, cambio_dado)

    if mejor is not None or len(parcial) >= len(mejor):
        return mejor

    sin_moneda = _cambio(n, monedas, cantidad_x_monedas, parcial, mejor, i + 1, cambio_dado)

    parcial.append(monedas[i])
    cantidad_x_monedas[monedas[i]] -= 1

    con_moneda = _cambio(n, monedas, cantidad_x_monedas, parcial, sin_moneda, i, cambio_dado + monedas[i])

    parcial.pop()
    cantidad_x_monedas[monedas[i]] += 1
    
    return con_moneda

"""
Tenemos un listado de proyectos a realizar, que tienen tiempo de inicio y tiempo de finalización. Contamos además con K equipos que pueden realizar los proyectos. Cada proyecto puede estar asignado a un único equipo (o ninguno, si no se realiza). No hay distinción entre los equipos (todos pueden realizar todos los proyectos). Un mismo equipo no puede estar trabajando en dos proyectos a la vez, aunque varios equipos pueden estar trabajando en proyectos diferentes en simultáneo sin problemas. Implementar un algoritmo greedy que determine la asignación de proyectos a los diferentes equipos, de tal manera que se maximice la cantidad de proyectos a realizar. Indicar y justificar la complejidad del algoritmo implementado.
"""
def proyectos(lista_proy: list[tuple[int, int]], K: int):
    # proy = (ini, fin); K equipos; 
    return _proyectos(lista_proy, 0, {i:[] for i in range(K)}, {i:[] for i in range(K)})

def _proyectos(lista_proy, i, parcial, mejor):
    if i == len(lista_proy):
        if cant_proy(parcial) > cant_proy(mejor): return parcial.copy()
        return mejor

    if cant_proy(parcial) + len(lista_proy) - i < cant_proy(mejor):
        return mejor

    proyecto = lista_proy[i]
    no_asigno = _proyectos(lista_proy, i + 1, parcial, mejor)
    asigno = no_asigno

    for equipo in parcial:
        if len(parcial[equipo]) == 0 or not hay_solapamiento_proyectos(parcial[equipo], proyecto):
            parcial[equipo].append(proyecto)
            asigno = _proyectos(lista_proy, i + 1, parcial, asigno)
            parcial[equipo].pop()

    return asigno

def cant_proy(dicc):
    cnt = 0

    for k in dicc:
        cnt += len(dicc[k])

    return cnt

def hay_solapamiento_proyectos(equipo, proyecto):
    for p in equipo:
        if p[1] > proyecto[0] and p[0] < proyecto[1]:
            return True
    return False

"""
Patricio es el hermano de Juan (sí, el vago), y tiene una filosofía muy parecida a la de él. El problema es que la lleva a un extremo: no le interesa en lo más mínimo el dinero. Si fuera por Patricio, no agarraría la pala ningún día de su vida pero, por mala suerte, la vida no es tan sencilla. Su jefe ya le ha llamado la atención, por lo que sabe que no puede estar dos días seguidos sin trabajar. Tiene un arreglo de n valores, donde el elemento i indica el esfuerzo de trabajar el día i (cada día demanda un esfuerzo diferente). Patricio puede elegir trabajar un día, o no trabajar. Implementar un algoritmo que, por programación dinámica, obtenga el mínimo esfuerzo total (suma de esfuerzos) a trabajar en el período de n días, con la restricción que Patricio no puede estar dos días seguidos sin trabajar. También escribir el algoritmo que permita reconstruir la solución. Indicar y justificar la complejidad del algoritmo implementado (el de programación dinámica, y también el de la reconstrucción).
"""
# OPT[i] = min(E_i + OPT[i - 1], E_i + OPT[i - 2])
def pato(esfuerzos: list[int]):
    if len(esfuerzos) < 2: return esfuerzos

    opt = [0 for _ in range(len(esfuerzos))]
    opt[0] = esfuerzos[0]
    opt[1] = min(esfuerzos[0], 0) + esfuerzos[1]

    for i in range(2, len(esfuerzos)):
        opt[i] = esfuerzos[i] + min(opt[i - 1], opt[i - 2])

    return pato_reconst(opt, esfuerzos)

def pato_reconst(opt, E):
    dias, i = [], len(opt) - 1 if opt[-1] < opt[-2] else len(opt) - 2

    while i >= 0:
        if i == 0:
            dias.append(0)
            break
        elif i == 1:
            dias.append(1)
            break
        else:
            if E[i] + opt[i - 1] < E[i] + opt[i - 2]:
                dias.append(i)
                i -= 1
            else:
                dias.append(i)
                i -= 2

    return dias[::-1]

if __name__ == "__main__":
    print(pato([0,7,8,4,3,9]))
"""
Laura está de viaje por Japón y entró a un Centro Pokemon, a comprar merchandising. Va a tratar de llevarse todo lo más valioso (para ella) que pueda y que entre en su mochila. Tiene 2 limitaciones. La primera: no puede guardar más peso que lo que permita su mochila (tiene límite hasta W ). La segunda: como sabe que puede entrar en un estado de locura e inconciencia temporal, se puso un límite que no comprará por más de P precio en total (es decir, la suma de todo lo comprado). Cada producto tiene 3 valores asociados: su valor (vi , que Laura definió en base a su subjetividad), su precio (pi ) y su peso (wi ). Implementar un algoritmo que, utilizando programación dinámica, permita determinar qué productos debe comprar Laura tal que no superen el peso máximo que puede llevar y el precio máximo dispuesto a pagar, y que logre maximizar el valor obtenido (dados por la suma de los elementos comprados). También escribir el algoritmo que permita reconstruir la solución. Indicar y justificar la complejidad del algoritmo implementado.
"""
# OPT[i][w][p] = max(V_i + OPT[i - 1][w - wi][p - pi], OPT[i-1][w][p]) si w - wi >= 0 and p - pi >= 0 else opt[i - 1][w][p]
def mochi(elementos: list[tuple[int, int, int]], W, P):
    # elementos = (valor, peso, precio)
    opt = [[[0 for _ in range(P + 1)] for _ in range(W + 1)] for _ in range(len(elementos) + 1)]

    for i in range(1, len(elementos) + 1):
        for w in range(1, W + 1):
            for p in range(1, P + 1):
                vi, wi, pi = elementos[i - 1]
                if w - wi >= 0 and p - pi >= 0:
                    opt[i][w][p] = max(vi + opt[i - 1][w - wi][p - pi], opt[i - 1][w][p])
                else:
                    opt[i][w][p] = opt[i - 1][w][p]

    return recontruccion_mochi(elementos, len(elementos), W, P, opt)

def recontruccion_mochi(elementos, i, W, P, opt):
    mochila = []

    while i > 0:
        vi, wi, pi = elementos[i - 1]
        if W - wi >= 0 and P - pi >= 0 and vi + opt[i - 1][W - wi][P - pi] > opt[i - 1][W][P]:
            mochila.append(elementos[i - 1])
            W -= wi
            P -= pi

        i -= 1

    return mochila[::-1]

"""
Sea G un grafo dirigido “camino” (las aristas son de la forma (vi , vi+1 )). Cada vertice tiene un valor (positivo). Implementar un algoritmo que, utilizando programación dinámica, obtenga el Set Independiente de suma máxima dentro de un grafo de dichas características. También escribir el algoritmo que permita reconstruir la solución. Indicar y justificar la complejidad del algoritmo implementado (el de programación dinámica, y también el de la reconstrucción).

OPT[i] = max(V_i + OPT[i - 2], OPT[i - 1])
OPT[0] = V_0
"""
def max_ind_set(grafo):
    if len(grafo) == 0: return set()
    if len(grafo) == 1: return set(grafo.obtener_vertices())

    opt = [0 for _ in grafo]
    v_inicial, segundo, v = obtener_informacion(grafo)
    opt[0] = v_inicial
    opt[1] = max(v_inicial, segundo)

    for i in range(2, len(grafo)):
        opt[i] = max(v[i] + opt[i - 2], opt[i - 1])

    return reconstruccion(v, opt)

def reconstruccion(v, opt):
    camino, i = [], 0

    while i >= 0:
        if i == 0:
            camino.append(v[i])
            break

        if i == 1:
            camino.append(v[i])
            break

        if v[i] + opt[i - 2] > opt[i - 1]:
            camino.append(v[i])
            i -= 2

        else:
            i -= 1

    return camino[::-1]

def obtener_informacion(grafo):
    # v_inicial, segundo, v = obtener_informacion(grafo)
    grados_entr = {v: 0 for v in grafo}

    for v in grafo:
        for w in grafo.adyacentes(v):
            grados_entr[w] += 1

    primer_vert, segundo_vert = None, None
    for v, gr in grados_entr.items():
        if gr == 0:
            primer_vert = v
            break

    segundo_vert = grafo.adyacentes(primer_vert)[0]

    verts_en_orden = []
    v, i = primer_vert, 0
    while i < len(grafo):
        verts_en_orden.append(v)
        v = grafo.adyacentes(v)[0]
        i += 1

    return primer_vert, segundo_vert, verts_en_orden

"""
Dado un arreglo de números positivos, donde cada elemento representa el máximo número de pasos que podemos dar desde esa posición, implementar un algoritmo que, utilizando programación dinámica determine la menor cantidad de saltos a realizar para llegar al final del arreglo (comenzamos en la posición 0). También escribir el algoritmo que permita reconstruir la solución. Indicar y justificar la complejidad del algoritmo implementado.

Por ejemplo, si el arreglo es [2, 3, 1, 1, 4], la solución óptima es ir desde la posición 0 a la posición 1 (saltando 1 lugar, teniendo máximo 2 desde el inicio), y de allí a la posición 4 (saltando 3 lugares, que es el máximo desde dicha posición), logrando llegar al final en 2 saltos.

OPT[i] = 1 + min(OPT[i - j] para los j entre 0 e i tal que arr[j] <= i - j)
OPT[0] = 0
"""
def pasos(arr):
    if len(arr) == 0:
        return 0

    opt = [float("inf")  for _ in range(len(arr))]
    opt[0] = 0

    for i in range(len(arr)):
        for j in range(i):
            if arr[j] <= i - j:
                opt[i] = 1 + min(opt[i], opt[j])

    return recontruir_pasos(arr, opt)

def recontruir_pasos(arr, opt):
    pasos = []
    i = len(arr) - 1

    while i >= 0:
        if i == 0:
            pasos.append(0)
            break

        for j in range(i):
            if opt[i] == 1 + opt[j]:
                pasos.append(i)
                i = j
                break

    return pasos[::-1]

# Poligono
# Monedas

# D&C
"""
Sea A una matríz de n × n (con n ≥ 3) con todos valores diferentes. Definimos la vecindad de una celda como las 8 celdas vecinas
(arriba, abajo, derecha, izquierda, y las 4 diagonales), siempre que existan (en los bordes algunas no existirán). Un elemento A [i, j] es
un máximo local si su valor es estrictamente mayor que el valor de todas las celdas vecinas. Implementar un algoritmo de división y
conquista que encuentre un máximo local en tiempo O(n). Justificar adecuadamente la complejidad del algoritmo implementado.
"""

"""
Implementar un algoritmo de división y conquista que reciba un arreglo de K arreglos/listas ordenadas, cada una de H elementos
(es decir, en total hay n = K*H elementos) y devuelva un arreglo con todos los elementos, ya ordenados. El algoritmo debe utilizar la
información del enunciado para considerarse aprobable. NO utilizar un heap para resolver el problema, se está evaluando división y
conquista.
Una vez implementado, puede que no sea posible utilizar el Teorema Maestro para calcular su complejidad. Explicar por qué es el caso.
Dar cuál sería la complejidad con una breve justificación (no es necesario hacer una demostración). En caso que tu implementación sí
permita calcular su complejidad con el Teorema Maestro, recomendamos revisar que esté bien hecho y, si lo está, dar su complejidad
dada por el teorema.

Complejidad: O(n log K)
Como se tiene una cantidad de llamadas recursivas proporcional a la cantidad total de arreglos a operar, se
deben hacer log K llamados recursivos. Además, en 'mergear_ordenado' hay una llamada a 'intercalar', que
en el peor caso se llama con (H * K) / 2 elementos, con los cuales se hacen operaciones O(1), la complejidad
final es:
O(log k * (H*K)) = O(n log k)

"""
def mergear_ordenado(arreglos):
    if len(arreglos) == 1:
        return arreglos[0]

    k = len(arreglos) // 2
    izq = mergear_ordenado(arreglos[:k])
    der = mergear_ordenado(arreglos[k:])

    return intercalar(izq, der)

def intercalar(izq, der):
    ordenado, i, j = [], 0, 0

    while i < len(izq) and j < len(der):
        if izq[i] < der[j]:
            ordenado.append(izq[i])
            i += 1
        else:
            ordenado.append(der[j])
            j += 1

    ordenado.extend(izq[i:])
    ordenado.extend(der[j:])

    return ordenado

# Greedy
"""
Analicemos la siguiente variante del problema de scheduling que vimos en clase. Tenemos un procesador que puede operar 24 horas
al día, todos los días. Tenemos diferentes tareas, donde cada una tiene un horario de inicio y fin fijos. Si se decide realizar una
determinada tarea, esta se realiza todos los días. Considerar que algunos trabajos pueden empezar antes de la medianoche y terminar
luego de medianoche, y he aquí la diferencia con el problema de scheduling que vimos en clase.
Dada una lista de n tareas, implementar un algoritmo greedy que nos devuelva el listado de mayor cantidad de tareas que se
puedan realizar, considerando que el procesador solo puede ejecutar una tarea en un determinado momento. Indicar y justificar
la complejidad del algoritmo. Justificar por qué es un algoritmo Greedy. ¿El algoritmo da siempre la solución óptima? Si lo hace,
justificar, si no dar un contraejemplo.
Por ejemplo, si tenemos las tareas definidas por los siguientes intervalos:
(6 P.M., 6 A.M.), (9 P.M., 4 A.M.), (3 A.M., 2 P.M.), (1 P.M., 7 P.M.)
La solución óptima sería elegir el trabajo de (9 P.M., 4 A.M.) y el de (1P.M., 7 P.M.).

(Tambien hacer por BT)
"""
def sched_circ_gr(charlas):
    return

def sched_circ_bt(charlas: tuple[int, int]):
    # 0 -> 0 A.M.; 23 -> 11 P.M
    return _sched_circ_bt(charlas, set(), set(), 0)

def _sched_circ_bt(charlas: tuple[int, int], parcial: set, mejor: set, i: int):
    if i == len(charlas):
        if len(parcial) > len(mejor):
            return parcial.copy()
        return mejor

    if len(parcial) + len(charlas[i:]) <= len(mejor):
        return mejor

    charla = charlas[i]
    for elegida in parcial:
        if hay_solapamiento_circ(elegida, charla):
            return _sched_circ_bt(charlas, parcial, mejor, i + 1)

    no_doy_charla = _sched_circ_bt(charlas, parcial, mejor, i + 1)

    parcial.add(charla)
    doy_charla = _sched_circ_bt(charlas, parcial, no_doy_charla, i + 1)
    parcial.remove(charla)

    return doy_charla

def hay_solapamiento_circ(elegida, charla):
    hora_inicio_elegida, hora_fin_elegida = elegida
    hora_inicio_charla, hora_fin_charla = charla
    return esta_en_intervalo(charla, hora_inicio_elegida) or esta_en_intervalo(charla, hora_fin_elegida) or esta_en_intervalo(elegida, hora_inicio_charla) or esta_en_intervalo(elegida, hora_fin_charla)

def esta_en_intervalo(invervalo: tuple[int, int], hora: int):
    if invervalo[0] > invervalo[1]:
        # (22, 02)
        return hora > invervalo[0] or hora < invervalo[1]
    else:
        # (02, 04)
        return invervalo[0] < hora < invervalo[1]


"""
El explorador Roberto se embarcó en una misión para encontrar el legendario Templo de los Vientos. En el vasto desierto, hay oasis
donde puede recoger provisiones esenciales como agua y comida. Cada oasis tiene recursos limitados. Sin suficientes provisiones,
Roberto no podrá cruzar el desierto. Sólo vamos a considerar el hecho de tener k cantidad de provisiones (no si son una cosa u otra).
Implementar un algoritmo greedy que permita a Roberto llegar al templo con la menor cantidad de paradas posibles en los oasis.
Indicar y justificar la complejidad del algoritmo. Justificar por qué es un algoritmo Greedy. ¿El algoritmo da siempre la solución
óptima? Si lo hace, justificar, si no dar un contraejemplo. Datos que se reciben:
Una lista de n elementos que nos indica cuántas provisiones (en cantidad) se pueden conseguir en cada uno de los n oasis.
Una lista con las distancias del inicio de la travesía al primer oasis, del primero al segundo, del segundo al tercero, y así hasta el
final de la travesía (la lista tiene n + 2 elementos).
La cantidad de provisiones iniciales de Roberto.
Una constante KM_PROVISION que indica cuántas provisiones se debe consumir para caminar un KM.
"""

"""
Implementar un algoritmo greedy que dada una lista de intervalos de formato [a, b] (con a <= b) determine el menor conjunto
de intervalos que incluyan el mismo rango que los intervalos originales. Indicar y justificar la complejidad del algoritmo. Justificar
por qué es un algoritmo Greedy. ¿El algoritmo da siempre la solución óptima? Si lo hace, justificar, si no dar un contraejemplo.
Ejemplos:
[1, 3], [5, 7], [2, 4] → [1, 4], [5, 7]
[3, 5], [1, 2], [2, 3], [7, 10], [5, 7] → [1, 10]
[5, 8], [3, 7], [4, 5], [10, 15], [9, 13], [11, 14] → [3, 8], [9, 15]
[1.3, 2.8], [2.97, 3.2], [0, 1.5], [2.95, 3] → [0, 2.8], [2.95, 3.2]
Notar que, por ejemplo, para el primer ejemplo no sería válido definir el intervalo [1, 7] porque incluiría el rango [4, 5] el cual no
se encuentra incluído entre los originales.

Sea i un intervalo e i' otro intervalo
Optimo Local: unir i con i' si i[1] <= i'[0].
Optimo Global: minimizar la cantidad de intervalos que contengan a todos los intervalos.
Regla Greedy: unir a dos intervalos
Es Greedy? Sí, ya que el algoritmo sigue iterativamente la regla sencilla de unir dos intervalos en uno
si se cumple la condición i[1] <= i'[0]. En otro caso, se coloca en la 'lista_unidos' al arreglo 'i',
el cual va a ser reiniciado en la siguiente iteración como i'. Esta regla se repite iterativamente
y sin reconsiderar ni cambiar desiciones tomadas en el pasado.
Es Óptimo? Sí, es óptimo. Porque empezamos colocando siempre primero al mejor candidato, que es el de
menor a, siendo [a, b]. Luego, a la hora de extender el rango de ese arreglo, se considera a la lista [a', b']
tal que a' siempre cumple que a' >= a y cuando a' <= b, se modifica [a, b] para transformarla en [a, b'].

"""
def intervalos(lista: list[list[int, int]]) -> list[list[int, int]]:
    if len(lista) < 2:
        return lista
    
    lista = sorted(lista, key=lambda x: x[0])
    lista_unidos = []
    actual = lista[0]
    i = 1

    for i in range(len(lista)):
        if actual[1] < lista[i][0]:
            lista_unidos.append(actual)
            actual = lista[i]

        else:
            actual[1] = max(lista[i][1], actual[1])

    lista_unidos.append(actual)
    return lista_unidos

"""
Se tiene como posibles grupos sanguíneos de personas O, A, B y AB. Alguien con sangre tipo O sólo puede recibir sangre
tipo O. Alguien de sangre A sólo puede recibir sangre de tipo A u O. Alguien de sangre tipo B sólo puede recibir sangre
de tipo B u O. Alguien con sangre tipo AB puede recibir sangre de cualquier tipo. Se tienen las cantidades de bolsas de
sangre disponibles (SA , SB , SAB , SO ) y la cantidad de personas a tratar (PA , PB , PAB , PO ). Implementar un algoritmo
greedy que determine cómo se puede satisfacer la demanda de sangre (o si no puede hacerse). Indicar el orden del
algoritmo y justificar por qué el algoritmo propuesto es un algoritmo greedy.
"""

# BT
"""
Recordamos el problema de Interval Scheduling: Dado un conjunto de charlas a dar, con un horario de inicio y fin cada una, determinar
la máxima cantidad de charlas a dar de tal forma que no haya solapamiento de horarios entre ninguna de las elegidas (devolviendo
las charlas que logran esto). Resolver el problema de Interval Scheduling utilizando backtracking.
"""
def int_sched(charlas: list[tuple[int, int]]):
    charlas = sorted(charlas, key=lambda x: x[1])
    return _int_sched(charlas, set(), set(), 0)

def _int_sched(charlas, parcial, mejor, i):
    if i == len(charlas):
        if len(parcial) > len(mejor):
            return parcial.copy()
        return mejor

    if len(parcial) + len(charlas[i:]) <= len(mejor):
        return mejor

    candidata = charlas[i]
    for elegida in parcial:
        if hay_solapamiento_entre(elegida, candidata):
            return _int_sched(charlas, parcial, mejor, i + 1)

    no_doy_charla = _int_sched(charlas, parcial, mejor, i + 1)

    parcial.add(candidata)
    doy_charla = _int_sched(charlas, parcial, no_doy_charla, i + 1)
    parcial.remove(candidata)

    return doy_charla

def hay_solapamiento_entre(elegida, candidata):
    return candidata[0] <= elegida[1]
    
"""
El problema conocido como Feedback Vertex Set (FVS) indica: Dado un grafo (por simplificación, no dirigido), indicar vértices a
eliminar de dicho grafo de tal manera que el grafo quede acíclico.
En nuestro grafo cada vértice i tiene un valor positivo vi . Implementar un algoritmo que, por backtracking, encuentre el mínimo
FVS (es decir, el conjunto de vértices que sea un FVS, y sea de suma mínima). Si bien es obvio, el grafo no cuenta con una primitiva
tiene_ciclos (e, incluso, si la tuviera, sería poco conveniente usarla, recomendamos pensar por qué).
"""
def fvs(grafo):
    return set(grafo.obtener_vertices()) - _fvs(grafo, set(), set(), grafo.obtener_vertices(), 0)

def _fvs(grafo, parcial, mejor, vts, i):
    sum_parcial = sum(parcial)
    sum_mejor = sum(mejor)

    if i == len(vts):
        if sum_parcial > sum_mejor:
            return parcial.copy()
        return mejor

    if sum_parcial + sum(vts[i:]) <= sum_mejor:
        return mejor

    v = vts[i]

    sin_v = _fvs(grafo, parcial, mejor, vts, i + 1)

    if not genera_ciclo(grafo, v, parcial):
        parcial.add(v)
        con_v = _fvs(grafo, parcial, sin_v, vts, i + 1)
        parcial.remove(v)
        return con_v

    return sin_v

def genera_ciclo(grafo, v, seleccionados):
    # Si dos vecinos de v están en seleccionados y hay camino entre ellos, agregar a v cierra el ciclo
    if len(seleccionados) == 0: return False

    vecinos_v = [w for w in grafo.adyacentes(v) if w in seleccionados]

    for i in range(len(vecinos_v)):
        for j in range(i + 1, len(vecinos_v)):
            if estan_unidos(grafo, seleccionados, vecinos_v[i], vecinos_v[j]):
                return True

    return False

def estan_unidos(grafo, seleccionados, x, y):
    # Aca se chckea si hay camino (BFS)
    cola = Cola()
    cola.encolar(x)
    visitados = {x}

    while not cola.esta_vacia():
        w = cola.desencolar()

        if w == y:
            return True

        for k in grafo.adyacentes(w):
            if k in seleccionados and k not in visitados:
                cola.encolar(k)
                visitados.add(k)

    return False


"""
Implementar un algoritmo que, por backtracking, obtenga todos los posibles ordenamientos topológicos de un grafo
dirigido y acíclico.
"""
def todos_ord_top(grafo):
    return _todos_ord_top(grafo, 0, [], [], obtener_grados_entrada(grafo))

def _todos_ord_top(grafo, i, todos, parcial, grados_entrada):
    if i == len(grafo):
        if len(parcial) == len(grafo):
            todos.append(parcial.copy())
        return todos

    vertices_grado_0 = [v for v in grados_entrada if grados_entrada[v] == 0]

    for v in vertices_grado_0:
        del grados_entrada[v]
        for w in grafo.adyacentes(v):
            grados_entrada[w] -= 1
        parcial.append(v)

        _todos_ord_top(grafo, i + 1, todos, parcial, grados_entrada)

        grados_entrada[v] = 0
        for w in grafo.adyacentes(v):
            grados_entrada[w] += 1
        parcial.pop()

    return todos

def obtener_grados_entrada(grafo):
    gr = {v: 0 for v in grafo}

    for v in grafo:
        for w in grafo.adyacentes(v):
            gr[w] += 1

    return gr

# PD
"""
Implementar un algoritmo que, por programación dinámica, dado un grafo no dirigido y pesado, dos vértices s y t, y un número
k, determine el costo del camino mínimo entre s y t que utilice exactamente k aristas. El camino puede repetir vértices (es decir,
el camino puede no ser simple). También escribir el algoritmo que permita reconstruir la solución. Indicar y justificar la complejidad
del algoritmo implementado (el de programación dinámica, y también el de la reconstrucción).

opt[k][t] -> Costo del camino mínimo hacia t desde s usando k aristas.
opt[k][t] = min(PesoArista(t, Ady(t) + opt[k - 1][Ady(t)])
Caso Base: opt[0][s] = 0; opt[0][v != s] = +inf
"""
def camino_minimo(grafo, k, s, t):
    mapa = {v: i for i, v in enumerate(grafo)}
    opt = [[0 for _ in range(len(grafo))] for _ in range(k + 1)]

    for i in range(len(grafo)): opt[0][i] = float("inf")
    opt[0][mapa[s]] = 0

    for i in range(1, k + 1):
        for x in grafo:
            for w in grafo.adyacentes(x):
                opt[i][mapa[x]] = min(opt[i][mapa[x]], grafo.peso_arista(x, w) + opt[i - 1][mapa[w]])

    return opt[k][mapa[t]]

def reconstruir_camino(grafo, k, s, t, opt, mapa):
    camino = [t]
    v_actual = t
    while k > 0:
        for w in grafo.adyacentes(v_actual):
            if opt[k][mapa[v_actual]] == grafo.peso_arista(v_actual, w) + opt[k - 1][mapa[w]]:
                camino.append(w)
                v_actual = w
                k -= 1
                break

    return camino[::-1]
"""
En clase vimos una solución óptima del problema del cambio utilizando programación dinámica. Ahora planteamos un problema
similar: Implementar un algoritmo que dado una lista (ordenada) de monedas posibles y una cantidad de cambio a dar, devuelva la
cantidad de formas diferentes que hay para dar dicho cambio. El algoritmo a implementar debe ser también por programación
dinámica. Indicar y justificar la complejidad del algoritmo implementado.

OPT[i][j] -> Cantidad de formas de dar cambio para un monto 'j' usando la moneda i.
OPT[i][j] = OPT[i][j - monedas[i - 1]] + opt[i - 1][j]  # La suma de usar la moneda y con no usarla
Caso base: OPT[0] = 0
"""
def cambio(monedas: list[int], monto: int):
    opt = [[0 for _ in range(monto + 1)] for _ in range(len(monedas) + 1)]
    for i in range(len(monedas) + 1): opt[i][0] = 1

    for i in range(1, len(monedas) + 1):
        for j in range(1, monto + 1):
            if j - monedas[i - 1] >= 0:
                opt[i][j] = opt[i][j - monedas[i - 1]] + opt[i - 1][j]
            else:
                opt[i][j] = opt[i - 1][j]

    return opt[len(monedas)][monto]

def sched(tareas):
    mejor = []

    for ancla in tareas:
        compatibles = [t for t in tareas if ancla != t and son_compatibles(ancla, t)]
        compatibles.sort(key=lambda x: (x[1] - ancla[1]) % 24)

        parcial = [ancla]
        for tarea in compatibles:
            if son_compatibles(tarea, parcial[-1]):
                parcial.append(tarea)

        if len(parcial) > len(mejor):
            mejor = parcial

    return mejor

def son_compatibles(tarea, parcial):
    return not esta_en_intervalo(tarea, parcial[0]) and not esta_en_intervalo(tarea, parcial[1]) and not esta_en_intervalo(parcial, tarea[0]) and not esta_en_intervalo(parcial, tarea[1])

def esta_en_intervalo(invervalo, hora):
    if invervalo[0] <= invervalo[1]:
        return invervalo[0] < hora < invervalo[1]

    return hora > invervalo[0] or hora < invervalo[1]


def fibo(n: int):
    if n == 0:
        return 0, 1
    if n == 1:
        return 1, 1

    f_k, f_k1 = fibo(n // 2)

    if n % 2 == 0:
        return f_k * ((2 * f_k1) - f_k), (f_k1 ** 2 + f_k ** 2)

    return f_k1 ** 2 + f_k ** 2, (f_k * ((2 * f_k1) - f_k)) + (f_k1 ** 2 + f_k ** 2)

def clique_mayor_tamanio(grafo):
    vertices_clique = _clique(0, grafo.obtener_vertices(), set(), set())
    return armar_clique(vertices_clique)

def _clique(i, vertices, parcial, mejor):
    if i == len(vertices):
        if len(parcial) > len(mejor): return parcial.copy()
        return mejor

    if len(parcial) + len(vertices[i:]) <= len(mejor):
        return mejor

    t = vertices[i]
    for v in parcial:
        if not estan_unidos(v, t):
            return _clique(i + 1, vertices, parcial, mejor)

    sin_v = _clique(i + 1, vertices, parcial, mejor)

    parcial.add(t)
    con_v = _clique(i + 1, vertices, parcial, sin_v)
    parcial.remove(t)

    return con_v

def patricio(arr):
    # opt[i] representa el mínimo esfuerzo hecho hasta el día i.
    # opt[i] = e_i + min(opt[i - 1], opt[i - 2])
    # Casos base: len(arr) == 1 -> arr[0]; len(arr) == 1 -> min(arr[0], arr[1])
    if len(arr) < 2: return arr
    if len(arr) == 2: return min(arr[0], arr[1])
    opt = [0 for _ in range(len(arr))]
    opt[0], opt[1] = arr[0], min(arr[0], arr[1])

    for i in range(2, len(arr)):
        opt[i] = arr[i] + min(opt[i - 1], opt[i - 2])

    return reconstruir_patricio(len(arr) - 1, arr, opt)

def reconstruir_patricio(i, arr, opt):
    dias = []

    while i >= 0:
        if i == 0:
            dias.append(0)
            break

        if i == 1:
            dias.append(0 if arr[0] < arr[1] else 1)
            break

        if opt[i] == arr[i] + opt[i - 1]:
            dias.append(i)
            i -= 1

        else:
            dias.append(i)
            i -= 2

    return dias[::-1]

def kmerge(arreglos):
    if len(arreglos) == 1:
        return arreglos[0]

    n = len(arreglos) // 2

    izq, der = kmerge(arreglos[:n]), kmerge(arreglos[n:])

    return combinar(izq, der)

def combinar(izq, der):
    i, j, ordenado = 0,0,[]

    while i < len(izq) and j < len(der):
        if izq[i] < der[j]:
            ordenado.append(izq[i])
            i += 1

        else:
            ordenado.append(der[j])
            j += 1

    ordenado.extend(izq[i:])
    ordenado.extend(der[j:])
    return ordenado

def fes(grafo):
    comp_debil = componentes_debilmente_conexas(grafo, grafo.obtener_vertices())
    comp_con_ciclos = []

    for comp in comp_debil:
        if tiene_ciclo(grafo, comp):
            comp_con_ciclos.append(comp)

    vertices_en_comp_con_ciclos = set()
    for comp in comp_con_ciclos:
        for v in comp:
            vertices_en_comp_con_ciclos.add(v)

    return len(_fes(0, aristas(grafo), set(), set(), vertices_en_comp_con_ciclos))

def _fes(i, aristas, parcial, mejor, vertices_en_comp_con_ciclos):
    if i == len(aristas):
        if len(parcial) < len(mejor): return parcial.copy()
        return mejor

    if len(parcial) >= len(mejor):
        return mejor

    arista = aristas[i]
    v, w = arista
    if v not in vertices_en_comp_con_ciclos and w not in vertices_en_comp_con_ciclos:
        return _fes(i + 1, aristas, parcial, mejor, vertices_en_comp_con_ciclos)

    sin_arista = _fes(i + 1, aristas, parcial, mejor, vertices_en_comp_con_ciclos)
    grafo.quitar_arista(v, w)

    parcial.add(arista)

    con_arista = _fes(i + 1, aristas, parcial, sin_arista, vertices_en_comp_con_ciclos)

    parcial.remove(arista)

    return con_arista

"""
Independent set (ninguno es adyacente) suma maxima
# opt[i] representa la suma maxima de un independent set que incluya al vertice i
opt[i] = max(v_i + opt[adyacente a anterior], opt[anterior])
"""
def ind_set_max(grafo):
    orden_vertices = {}
    vertice_actual = obtener_vertice_gr0(grafo)
    i = 0

    while vertice_actual != None:
        orden_vertices[i] = vertice_actual

        if len(grafo.adyacentes(vertice_actual)) == 0:
            vertice_actual = None
        else:
            adyacentes = grafo.adyacentes(vertice_actual)
            vertice_actual = adyacentes[0]
            i += 1

    if len(orden_vertices) == 1:
        return {orden_vertices[0]}

    if len(orden_vertices) == 2:
        return {orden_vertices[0], orden_vertices[1]}
    
    opt = [0 for _ in range(len(grafo))]
    # sigo igual que otros ejercicios

def bin_packing(elementos, M):
    return _bin_packing(0, elementos, [], [[e] for e in elementos], M)

def _bin_packing(i, elementos, parcial, mejor, M):
    if i == len(elementos):
        if len(parcial) < len(mejor): return [contenedor.copy() for contenedor in parcial]
        return mejor

    if len(parcial) >= len(mejor):
        return mejor

    elem = elementos[i]
    for contenedor in parcial:
        if sum(contenedor) + elem > M:
            continue
        
        contenedor.append(elem)
        mejor = _bin_packing(i + 1, elementos, parcial, mejor, M)
        contenedor.pop()

    nuevo_cont = [elem]
    parcial.append(nuevo_cont)
    mejor = _bin_packing(i + 1, elementos, parcial, mejor, M)
    parcial.pop()

    return mejor

def mochila():
    return

def cantidad_formas_cambio(monedas, cambio):
    # opt[i][m] = Suma de opt[i - monedas[m]][m] si i - monedas[m] >= 0
    opt = [[0 for _ in range(len(monedas))] for _ in range(cambio + 1)]

    for i in range(cambio + 1):
        for m in range(len(monedas)):
            if i - monedas[m] >= 0:
                opt[i][m] = 1 + opt[i - monedas[m]][m]

    total_formas = 0
    for elemento in opt[-1]:
        total_formas += elemento

    return total_formas
