"""
Se tiene un sistema monetario (ejemplo, el nuestro). Se quiere dar “cambio” de una determinada
cantidad de plata. Implementar un algoritmo Greedy que devuelva el cambio pedido, usando la
mínima cantidad de monedas/billetes. El algoritmo recibirá un arreglo de valores del sistema
monetario, y la cantidad de cambio objetivo a dar, y debe devolver qué monedas/billetes deben
ser utilizados para minimizar la cantidad total utilizda. Indicar y justificar la complejidad
del algoritmo implementado. ¿El algoritmo implementado encuentra siempre la solución óptima?
Justificar si es óptimo, o dar un contraejemplo. ¿Por qué se trata de un algoritmo Greedy?
Justificar.
"""
def cambio(elementos_monetarios: float, a_cobrar: float) -> int:
    ordenado = sorted(elementos_monetarios, reverse=True)
    cant_cambio = 0

    i = 0
    while i < len(ordenado):
        if a_cobrar < ordenado[i]:
            i += 1
            continue
        cant_cambio += 1
        a_cobrar -= ordenado[i]

    return cant_cambio


if __name__ == "__main__":
    sistema_monetario = [20000,1000,2000,10000,100,200,500,10,20,50,0.5,0.25,2,0.01, 1]
    arr = [30000, 10000, 550, 123, 1250]
    #        2      1     2    4     3
    for x in arr:
        print("Pagamos $" + str(x) + " y nos diero cambio -> " + str(cambio(sistema_monetario, float(x))))
