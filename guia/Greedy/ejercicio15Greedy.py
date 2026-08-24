"""
Se tiene una colección de n libros con diferentes espesores, que pueden estar entre 1 y n
(valores no necesariamente enteros). Tu objetivo es guardar esos libros en la menor cantidad de
cajas. Todas las cajas disponibles son de la misma capacidad L (se asegura que L≥n). Obviamente,
no podés partir un libro para que vaya en múltiples cajas, pero sí podés poner múltiples libros
en una misma caja, siempre y cuando los espesores no superen esa capacidad L. Implementar un
algoritmo Greedy que obtenga las cajas, tal que se minimicen la cantidad de cajas a utilizar.
Indicar y justificar la complejidad del algoritmo implementado. Justificar por qué se trata de
un algoritmo greedy. ¿El algoritmo propuesto encuentra siempre la solución óptima? Justificar.
¿Qué cambios aplicarías si supieras que los espesores sólo fueran números enteros de un rango
acotado? Describir cómo afecta a la complejidad, y a su optimalidad.
"""

# Complejidad: O(n log n) por ordenamiento. El resto son operaciones O(1) y un ciclo que itera
# todo el arreglo haciendo operaicones O(1).

# Es un algoritmo greedy porque sigue la siguiente regla greedy: se van metiendo en cajas primero
# a los libros más angostos, buscando siempre ese óptimo local.

# No es óptimo. Contraejemplo: para L=4 y espesores=[1,2,2,3]. El Optimo es 2 [[2,2],[1,3]],
# pero el algoritmo devuelve [[1,2],[2],[3]], lo cual es 3.

# Si fueran números enteros de un rango acotado, primero dejame estudiar programación dinámica, negro.

def acomodar_libros(libros: list[float], L: float):
    espesores_ordenados = sorted(libros)
    cajas = []
    caja_actual = []
    espesor_acumulado = 0

    for espesor in espesores_ordenados:
        if espesor_acumulado + espesor > L:
            cajas.append(caja_actual)
            caja_actual = []
            espesor_acumulado = 0

        espesor_acumulado += espesor
        caja_actual.append(espesor)

    if espesor_acumulado != 0: cajas.append(caja_actual)
    return cajas

if __name__ == "__main__":
    print(acomodar_libros([1,2,2,3],4))