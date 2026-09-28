# 1

def aulas_charlas(charlas: list[tuple[int, int]]) -> list[tuple[int, int]]:
    ordenado = sorted(charlas, key=lambda x: x[1])
    lista_aulas = []

    for charla in ordenado:
        hay_aula_libre = False

        for aula in lista_aulas:
            if not hay_interseccion(aula[-1], charla):
                aula.append(charla)
                hay_aula_libre = True
                break

        if not hay_aula_libre:
            nueva_aula = [charla]
            lista_aulas.append(nueva_aula)

    return lista_aulas

def hay_interseccion(anterior: tuple[int, int], actual: tuple[int, int]) -> bool:
    return anterior[1] > actual[0]

# Regla Greedy: si no hay solapamiento entre el fin de
# la charla anterior y el inicio de la proxima, las agrego en
# el mismo aula. En otro caso, busco otro aula u ocupo una nueva.

# 2 Falta
def mayor_cantidad_tareas(tareas):
    ordenado = sorted(tareas, key=lambda x: horario(x))
    print(ordenado)
    lista_tareas = [ordenado[0]]

    for i in range(1, len(ordenado)):
        if not hay_interseccion(lista_tareas[-1], ordenado[i]):
            lista_tareas.append(ordenado[i])

    return lista_tareas

# 3
KM_PROVISION = 2
def roberto(proviciones: list[int], dist: list[int], prov_disponible: int):
    # n oasis; len(proviciones) = n; len(dist) = n + 2

    i = 0
    #heap = Heap(max_heap_proviciones)
    paradas = []
    km_caminables = prov_disponible / KM_PROVISION

    while i < len(dist):
        while km_caminables - dist[i] < 0: # por si un solo reabastesimiento no alcanza
            #if not heap.esta_vacio():
            #    paradas.append(heap.ver_max())
            #    km_caminables += heap.desencolar()
            #else:
            #    return None
            return # No va: es para que no tire error

        #if i < len(proviciones):
        #    heap.encolar(proviciones[i])

        km_caminables -= dist[i]
        i += 1

    return len(paradas)

# ¿Es Greedy? Sí, ya que, al momento de recargar proviciones en los mejores oasis alcanzados
# hasta ese momento, estoy persiguiendo un óptimo local, el cual se repite iterativamente
# hasta llegar al destino y nunca va a ser modificado ni alterado.

# Complejidad Temporal: sea 'n' la cantidad de proviciones.
# Se crean un heap, una lista y dos variables. Eso es O(1).
# Luego, mientras halla no se halla llegado y se hallan consumido todas las proviciones,
# se hace un append en una lista (O(1)) y se desencola el heap (O(log n)). En el peor caso, esto se
# repite 'n' veces. Potencialmente también se pueden encolar 'n' elementos en el heap.
# Por lo tanto, en el peor caso, la complejidad temporal es O(n log n).

# ¿Es optimo? Sí, porque siempre selecciono el oasis que más proviciones da en
# el momento que me quedo si proviciones, permitendo descubrir la mayor cantidad
# de oasis posibles y quedarme en cada iteracion con el mejor.


def horario(hora: tuple[str, str]) -> int:
    hora, parte_dia = hora[1].split()
    hora_int = int(hora)

    if "A.M" in parte_dia:
        return hora_int + 12

    return hora_int

# 4
def robo(farmacos: list[tuple[str, int, int]], L: int) -> list[tuple[str, int]]:
    # (nombre, cantidad ml, precio)
    mas_caro_a_mas_barato = sorted(farmacos, key=lambda x: x[2]/x[1], reverse=True)
    robados = []
    i = 0

    while L >= 0:
        if i == len(farmacos):
            break

        farmaco, ml, _ = mas_caro_a_mas_barato[i]

        if L - ml <= 0:
            robados.append((farmaco, L))
            break

        robados.append((farmaco, ml))
        L -= ml
        i += 1

    return robados

# Es Greedy? Sí, es greedy porque el código iterativamente lleva a cabo la siguiente
# regla Greedy: en cada iteración selecciona el fármaco de mayor ratio precio/cantidad
# (este es nuestro optimo local), hasta que no hallan más fármaco o nos quedemos sin 
# capacidad de ML a robar. Esto se repite iterativamente hasta alcanzar el máximo
# global, el cual es maximizar el monto a robar.

# Es Optimo? Sí, debido a que, gracias a siempre elegir el médicamento de mayor ratio 
# precio/cantidad en cada iteración y disponiendo de la flexibilidad de fraccionar
# la cantidad a robar, siempre se selecciona la alternativa objetivamente mejor (a
# direfencia de otros problemas, como el de la mochila, en el cual, a pesar de que un
# objeto tenga un mejor ratio, pero su peso es muy elevado y no es fraciconable, se
# termina eligiendo una opción peor, pero que entre).

# Complejidad Temporal: O(n log n). Por ordenamiento. El ciclo while es O(n), ya que,
# en el peor caso, itera los 'n' farmacos, haciendo operaciones O(1).

# 5
def max_matching(grafo):
    matching = []

    while len(grafo) > 0:
        menor_v,cnt_ady = obtener_menor_v(grafo)
        if cnt_ady == 0:
            grafo.borrar_vertice(menor_v)
            continue
        
        ady = grafo.adyacentes(menor_v)[0]

        matching.append((menor_v, ady))

        grafo.borrar_arista(menor_v, ady)
        grafo.borrar_vertice(menor_v)
        grafo.borrar_vertice(ady)

    return matching

def obtener_menor_v(grafo):
    menor, cnt_ady = None, float("inf")

    for v in grafo:
        if len(grafo.adyacentes(v)) < cnt_ady:
            menor = v
            cnt_ady = len(grafo.adyacentes(v))

    return menor, cnt_ady

# Complejidad Temporal: O(V^2). Por cada vertice, realiza una operacion O(V) (buscar
# el menor vertice). El resto de las operaciones son O(1).

# Es Greedy? Sí, ya que iterativamente busca un óptimo local para llegar a un óptimo
# global. En este ejercicio en concreto, el óptimo local es agregar a una lista a 
# aquellas aristas cuyos nodos tienen el grado mas bajo posible y eliminandolos del
# grafo para mantener la estructura actualizada.

# Es optimo? Sí, debido a que si vamos completando empezando de aristas de menor grado,
# estamos maximizando la existencia de potenciales aristas que usaremos para conectar 
# con otros vertices. En cambio, si arrancamos de un vertice con una cantidad relativamente
# grande de aristas, estaríamos desperdiciando muchas aristas y vertices que, si hubiesen
# sido usados en el momento correcto, habrian habido mas aristas disponibles.

"""
12- Implementar un algoritmo Greedy que busque aproximar la solución óptima al problema del mínimo Vertex Cover:
dado un grafo, obtener el mínimo Vertex Cover del mismo. Indicar la complejidad del algoritmo implementado,
dar un contraejemplo para el algoritmo implementado y justificar por qué el algoritmo implementado es un
algoritmo greedy.
"""
def aprox_vertex(grafo):
    # Regla Greedy: Pongo en vertex cover aquellos vertices cuyo grado es mayor.
    vertex = set()

    while True:
        if len(grafo) == 0:
            break

        vert_mayor_grado = obtener_vertice_mas_grado(grafo)

        if len(grafo.adyacentes(vert_mayor_grado)) == 0:
            break

        vertex.add(vert_mayor_grado)
        grafo.borrar_vertice(vert_mayor_grado)

    return vertex

def obtener_vertice_mas_grado(grafo):
    dicc = {w:len(grafo.adyacentes(w)) for w in grafo}
    return max(dicc, key=dicc.get)

"""
Complejidad Temporal:
Sea V la cantidad de vertices.
En el peor caso, se recorren todos los vertices del grafo (O(V)), se obtiene
el vertice de mayor grado (O(V)), checkeamos que el vertice no esté cubierto
O(V) y lo agregamos al set (O(1)), despues borramos el vertice (O(1)). Por
lo tanto, la complejidad es O(V^2).

No es optimo. Por ejemplo, en el grafo

    X  ---- X ---- X
  /
X
  \
    X ---- X

Mi algoritmo puede elejir:

      ---- X ---- 
  /
X
  \
     ---- X

Pero el optimo es:
      ---- X ---- 
  /

  \
    X ---- 

"""


if __name__ == "__main__":
    c = [(10,12), (11,13), (13,14), (14, 15), (16, 17)]
    c2 = [("6 P.M.", "6 A.M."), ("9 P.M.", "4 A.M."), ("3 A.M.", "2 P.M."), ("1 P.M.", "7 P.M.")]
    print(mayor_cantidad_tareas(c2))
