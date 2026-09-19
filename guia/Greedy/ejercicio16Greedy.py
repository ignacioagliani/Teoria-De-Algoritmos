from grafo import Grafo

# Regla Greedy: revisamos estado actual y filtramos en cada iteración aquellos que no pueden ser invitados porque tienen menos de cuatro conocidos.

# ¿Es Óptimo? Sí. Porque no existe ningún elementos que pudo ser invitado y que no invitemos. Solo sacamos de la lista aquellos que definitivamente no pueden ser invitados.

def obtener_invitados(conocidos):
    invitados = set()
    
    for p1,p2 in conocidos:
        invitados.add(p1)
        invitados.add(p2)

    while True:
        if len(conocidos) == 0:
            return []
            
        menos_conocido, lista_conocidos = obtener_menos_conocido(conocidos)
        if len(lista_conocidos) < 4:
            borrar_persona(menos_conocido, invitados, conocidos)
        else:
            break

    return list(invitados)

def obtener_menos_conocido(conocidos):
    dicc = completar_dicc(conocidos)
    menos = min(dicc, key=lambda x: len(dicc[x]))
    return menos, dicc[menos] 

def completar_dicc(conocidos):
    d = {}

    for v,m in conocidos:
        if v in d:
            d[v].append(m)
        else:
            d[v] = [m]
        if m in d:
            d[m].append(v)
        else:
            d[m] = [v]

    return d

def borrar_persona(menos_conocido, invitados, conocidos):
    invitados.remove(menos_conocido)

    tuplas_a_borrar = []
    for p1,p2 in conocidos:
        if p1 == menos_conocido or p2 == menos_conocido:
            tuplas_a_borrar.append((p1,p2))

    for t in tuplas_a_borrar: conocidos.remove(t)

# Complejidad Temporal: O(V + E).