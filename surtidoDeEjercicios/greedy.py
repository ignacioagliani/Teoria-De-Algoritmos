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
