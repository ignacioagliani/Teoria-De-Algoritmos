# Regla: no puede estar dos días seguidos sin trabajar.
# Puede elegir trabajar un día, o no trabajar.
# Devolver minimo esfuerzo
# T N T T N T

# 'x' -> Esfuerzo hasta el dia x.
#                                         * x + Opt(x - 1)
#                                       /
# Ecuación de Recurrencia: Opt(x) = min
#                                       \
#                                         **x-1 + Opt(x - 2)

# * : trabajo hoy, pero no estoy forzado a trabajar ayer.
# **: no trabajo hoy, pero tengo que haber trabajado ayer.

def patricio_mas_vago(esfuerzos: list[int]) -> list[int]:
    reconstruido = []

    if len(esfuerzos) == 1: return reconstruir([0], reconstruido, 0, [0])
    if len(esfuerzos) == 2: return reconstruir([0], min(esfuerzos[0],esfuerzos[1], reconstruido, 1, [0, min(esfuerzos[0],esfuerzos[1])]))

    minimo_esfuerzo = [0 for _ in range(len(esfuerzos))]
    minimo_esfuerzo[1] = min(esfuerzos[0], esfuerzos[1])
    for i in range(2, len(esfuerzos)):
        minimo_esfuerzo[i] = min(esfuerzos[i] + minimo_esfuerzo[i - 1], esfuerzos[i - 1] + minimo_esfuerzo[i - 2])

    return reconstruir(esfuerzos, reconstruido, len(esfuerzos) - 1, minimo_esfuerzo)

def reconstruir(esfuerzos: list[int], reconstruido: list[int], i: int, opt: list[int]) -> list[int]:
    if i == 0:
        return reconstruido

    if esfuerzos[i] + opt[i - 1] < esfuerzos[i - 1] + opt[i - 2]:
        reconstruido.insert(0, esfuerzos[i])
        return reconstruir(esfuerzos, reconstruido, i - 1, opt)

    reconstruido.insert(0, esfuerzos[i - 1])
    return reconstruir(esfuerzos, reconstruido, i - 2, opt)

if __name__ == "__main__":
    esf = [1,2,3,2,4,1,2,0,1,6,0,2,1]
    menos_esf = patricio_mas_vago(esf)
    print(menos_esf)
