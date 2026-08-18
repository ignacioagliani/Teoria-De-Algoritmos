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

def juan_el_vago(dias_laborables: list[int]):
    if len(dias_laborables) == 0: return 0
    if len(dias_laborables) == 1: return dias_laborables[0], reconstruccion(dias_laborables,dias_laborables)
            
    opt = [0 for _ in range(len(dias_laborables))]
    opt[0], opt[1] = dias_laborables[0], max(dias_laborables[1], dias_laborables[0])

    for i in range(2, len(dias_laborables)):
        opt[i] = max(dias_laborables[i] + opt[i - 2], opt[i - 1])

    return opt[-1], reconstruccion(opt, dias_laborables)

def reconstruccion(opt, dias):
    # Si dia i > dia i-1, usar dia i; ignorar en otro caso.
    if len(dias) <= 1:
        return dias
    
    i = len(opt) - 1
    dias_trabajo = []
    while i >= 0:
        if i >= 2 and opt[i] == dias[i] + opt[i - 2]:
            dias_trabajo.insert(0, dias[i])
            i -= 2
    
        elif i == 1:
            if opt[1] == dias[1]:
                dias_trabajo.insert(0, dias[1])
            else:
                dias_trabajo.insert(0, dias[0])
            return dias_trabajo

        elif i == 0:
            dias_trabajo.insert(0, dias[0])
            return dias_trabajo

        else:
            i -= 1

    return dias_trabajo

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
