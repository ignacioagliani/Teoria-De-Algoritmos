"""
Tenemos unos productos dados por un arreglo R, donde R[i] nos dice el precio del producto.
Cada día podemos y debemos comprar uno (y sólo uno) de los productos, pero vivimos en una era
de inflación y los precios aumentan todo el tiempo. El precio del producto i el día j es
R[i]^j+1 (j comenzando en 0). Implementar un algoritmo greedy que nos indique el precio
mínimo al que podemos comprar todos los productos. Indicar y justificar la complejidad del
algoritmo implementado. ¿El algoritmo implementado encuentra siempre la solución óptima?
Justificar. ¿Por qué se trata de un algoritmo Greedy? Justificar ¿Qué modificaciones se
deben realizar para un estado de deflación, con productos que bajan de precio todo el tiempo?
"""
def precio_minimo_producto(R: list[int]):
    lista_mas_caros_primero = sorted(R, reverse=True)
    precio_final = 0
    j = 0

    for i in range(len(lista_mas_caros_primero)):
        precio_final += lista_mas_caros_primero[i] ** (j + 1)
        j += 1

    return precio_final

"""
Complejidad del Algoritmo: O(n log n) -> Por ordenamiento.

Sí, siempre encuentra la mejor solución, porque siempre es más conveniente comprar
los productos más caros primero, ya que si los compramos en otro orden, el precio final
al consumidor va a ser mayor.

El algoritmo es Greedy ya que sigue la regla Greedy de comparar primero los productos más
caros, persiguiendo siempre ese óptimo local a la hora de tomar una desición.

En el caso de una economía deflacionaria, lo mejor sería comprar los productos más baratos
primero y dejar para lo último los más caros, ya que mientra más tiempo pase, más económico será
el producto final.
"""

if __name__ == "__main__":
    precios = [12, 321,543,2,234]
    print(precio_minimo_producto(precios))
