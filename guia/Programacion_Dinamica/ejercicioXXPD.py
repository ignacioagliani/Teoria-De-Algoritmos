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
    ordenadas_mas_tarde_terminan_ultimo = sorted(charlas, lambda x: x[1], reverse=True)

    opt = [0 for _ in range(len(charlas))]

    for j in range(1, len(charlas)):
        opt[j] = max(charlas[j][2] + ultimo_compatible(charlas, charlas[j][0]), opt[j - 1])

    return reconstruir_charlas(opt, ordenadas_mas_tarde_terminan_ultimo)

def reconstruir_charlas(opt: list[tuple[int, int, int]]) ->  list[tuple[int, int, int]]:
    return []

def ultimo_compatible(charlas, hora_inicio):
    if len(charlas) == 1:
        return charlas[0]

    medio = len(charlas) // 2

    if charlas[medio][0] > hora_inicio:
        


if __name__ == "__main__":
    c = [(13,17,23),(9,14,20),(18,20,15),(16,19,13),(22,24,5)]
    print(charlas_mas_importantes(c))