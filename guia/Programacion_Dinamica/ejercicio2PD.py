"""
Dada un aula/sala donde se pueden dar charlas. Las charlas tienen horario de inicio y fin.
Además, cada charla tiene asociado un valor de ganancia. Implementar un algoritmo que,
utilizando programación dinámica, reciba un arreglo que en cada posición tenga una charla
representada por una tripla de inicio, fin y valor de cada charla, e indique cuáles son las
charlas a dar para maximizar la ganancia total obtenida. Indicar y justificar la complejidad
del algoritmo implementado.
"""
#                                       dar charla: valor_j + Opt(j - 1)  si j >= 1
#                                     /                                   
# Ecuación de Recurrecia: Opt(j) = max
#                                     \
#                                       no darla: Opt(j - 1) 

def charlas_mas_importantes(charlas: list[tuple[int, int, int]]) -> list[tuple[int, int, int]]:
    if len(charlas) == 0 or len(charlas) == 1: return charlas
    ordenadas_mas_tarde_terminan_ultimo = sorted(charlas, key=lambda x: x[1])

    opt = [0 for _ in range(len(charlas) + 1)]

    for j in range(1, len(charlas) + 1):
        opt[j] = max(ordenadas_mas_tarde_terminan_ultimo[j-1][2] + opt[ultimo_compatible(ordenadas_mas_tarde_terminan_ultimo, 0, j - 2, ordenadas_mas_tarde_terminan_ultimo[j-1][0])], opt[j - 1])

    solucion = []
    return reconstruir_charlas(opt, ordenadas_mas_tarde_terminan_ultimo, solucion, len(charlas))

def reconstruir_charlas(opt, charlas, solucion, j) ->  list[tuple[int, int, int]]:
    if j == 0:
        return solucion

    if charlas[j - 1][2] + opt[ultimo_compatible(charlas, 0, j - 2, charlas[j - 1][0])] > opt[j - 1]:
        solucion.insert(0, charlas[j - 1])
        return reconstruir_charlas(opt, charlas, solucion, ultimo_compatible(charlas, 0, j - 2, charlas[j - 1][0]))
    else:
        return reconstruir_charlas(opt, charlas, solucion, j - 1)

def ultimo_compatible(charlas, ini, fin, hora_inicio) -> int:
    # Devuelve el valor de la ultima charla usable
    if ini > fin:
        # No hay charlas
        return 0
    
    if ini == fin:
        # Hay solo una
        return ini + 1 if charlas[ini][1] <= hora_inicio else 0

    medio = (ini + fin) // 2

    if charlas[medio][1] <= hora_inicio:
        derecha = ultimo_compatible(charlas, medio + 1, fin, hora_inicio)
        return derecha if derecha != 0 else medio + 1

    return ultimo_compatible(charlas, ini, medio - 1, hora_inicio)

if __name__ == "__main__":
    c = [(13,17,23),(9,14,20),(18,20,15),(16,19,13),(22,24,5)]
    # Salida Esperada: [(13,17,23), (18,20,15), (22,24,5)]
    print(charlas_mas_importantes(c))
