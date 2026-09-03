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
    heap = Heap(max_heap_proviciones)
    paradas = []
    km_caminables = prov_disponible / KM_PROVISION

    while i < len(dist):
        while km_caminables - dist[i] < 0: # por si un solo reabastesimiento no alcanza
            if not heap.esta_vacio():
                paradas.append(heap.ver_max())
                km_caminables += heap.desencolar()
            else:
                return None

        if i < len(proviciones):
            heap.encolar(proviciones[i])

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

if __name__ == "__main__":
    c = [(10,12), (11,13), (13,14), (14, 15), (16, 17)]
    c2 = [("6 P.M.", "6 A.M."), ("9 P.M.", "4 A.M."), ("3 A.M.", "2 P.M."), ("1 P.M.", "7 P.M.")]
    print(mayor_cantidad_tareas(c2))
