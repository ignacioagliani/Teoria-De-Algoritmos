"""
Tenemos tareas con una duración y un deadline (fecha límite), pero pueden hacerse en cualquier momento, intentando que se hagan antes del deadline. Una tarea puede completarse luego de su deadline, pero ello tendra una penalización de latencia. Para este problema, buscamos minimizar la latencia máxima en el que las tareas se ejecuten. Es decir, dados los arreglos de: T tiempo de duraciones de las tareas y L representando al deadline de cada tarea, si definimos que una tarea i empieza en Si​, entonces termina en Fi=Si+Ti, y su latencia es Li=Fi−DiLi​=Fi​−Di​ (si Fi>DiFi​>Di​, sino 0). Nuestra latencia máxima será aquella ii que maximice el valor LiLi​. Implementar un algoritmo que defina en qué orden deben realizarse las tareas, sabiendo que al terminar una tarea se puede empezar la siguiente. Indicar y justificar la complejidad del algoritmo implementado.

Devolver un arreglo de tuplas, una tupla por tarea, en el orden en que deben ser realizadas, y que cada tupla indique: (el tiempo Ti​ de la tarea i, y la latencia resultante LiLi​ de esa tarea).

¿El algoritmo implementado encuentra siempre la solución óptima? Justificar. ¿Por qué se trata de un algoritmo Greedy? Justificar
"""

# Regla Greedy: siempre inserto en el arreglo aquellas tareas de menor deadline.

# ¿Por qué es un algoritmo Greedy? Porque se incvorpora al arreglo la mejor alternativa local
# actual (tareas de menor deadline, para minimizar la latencia máxima). Esto se repite para
# todas las tareas.

# ¿Es Óptimo? Sí.

def menor_latencia_maxima(lista: list[tuple[int,int]]) -> list[tuple[int,int,int]]:
    ordenado_menor_a_mayor_dl = sorted(lista, key=lambda x: x[1])
    arreglo_tiempo_tarea_latencia = []
    i = 0

    for tarea in ordenado_menor_a_mayor_dl:
        tiempo, deadline = tarea
        if deadline - tiempo >= 0: arreglo_tiempo_tarea_latencia.append((tiempo, i, 0))
        else: arreglo_tiempo_tarea_latencia.append((tiempo, i, tiempo - deadline))
        i += 1

    return arreglo_tiempo_tarea_latencia

# Complejidad: O(n log n) por ordenamiento.