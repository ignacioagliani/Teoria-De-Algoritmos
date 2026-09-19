"""
Juan es ambicioso pero también algo vago. Dispone de varias ofertas de trabajo diarias, pero
no quiere trabajar dos días seguidos. Dado un arreglo con el monto esperado a ganar cada día,
determinar, por programación dinámica, el máximo monto a ganar, sabiendo que no aceptará
trabajar dos días seguidos. Hacer una reconstrucción para verificar qué días debe trabajar.
Indicar y justificar la complejidad del algoritmo implementado
"""

#                                        Laburo día i: sueldo[i] + Opt(i - 2) | Sueldo del día i sumado con el sueldo de dos dias antes
#                                      /
# Ecuación de Recurrencia Opt(x) = max
#                                      \  
#                                        No laburo día i: Opt(i - 1)          | Sueldo del día anterior

def juan_el_vago(trabajos):
    # Caso Base: 0 trabajos -> []
    # Caso Base: 1 trabajo -> [0]
    # Caso Base: 2 trabajos -> max entre primer dia y segundo

    # OPT(x) = max(v + OPT(x - 2), OPT(x - 1))
    if len(trabajos) == 0: return []
    if len(trabajos) == 1: return [0]

    opt = [0] * len(trabajos)
    opt[0] = trabajos[0]
    opt[1] = max(trabajos[0], trabajos[1])

    for i in range(2, len(trabajos)):
        opt[i] = max(trabajos[i] + opt[i - 2], opt[i - 1])

    return reconstruir(trabajos, opt)

def reconstruir(trabajos, opt):
    dias_trabajados = []
    i = len(trabajos) - 1
    while i >= 0:
        if i == 0:
            dias_trabajados.append(0)
            break
        if i == 1:
            if opt[1] > opt[0]:
                dias_trabajados.append(1)
            else:
                dias_trabajados.append(0)
            break
        
        elif trabajos[i] + opt[i - 2] > opt[i - 1]:
            dias_trabajados.append(i)
            i -= 2

        else:
            i -= 1

    return dias_trabajados[::-1]

# Complejidad Temporal: O(n), siendo 'n' la cantidad de dias disponibles totales que Juan puede
# elejir para trabajar.

if __name__ == "__main__":
    dias = [10,3,34,50] # opt = [10, 10, 44, 60]
    dias2 = [40,30]
    dias3 = [3]
    dias4 = [10, 30, 5]

    sueldo, dias_reconstruidos = juan_el_vago(dias)
    #resultado esperado: 60 | [10, 60]
    print(f"{sueldo} | {dias_reconstruidos}")
