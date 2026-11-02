"""
6. Definir el problema de decisión de las N-Reinas. Usar que N-Reinas es un problema NP-Completo para
demostrar que Demostrar que Independent Set es un problema NP-Completo.
"""

# Definición de N-Reinas: dado un tablero de ajedrez de NxN, ¿es posible ubicar N reinas en el tablero, de
# manera tal que no se coman unas con otras?

# ¿Independent Set pertenece a NP?

# Sí, pues existe un validador que, en tiempo polinomial, nos dice si un conjunto de vertices
# son un independent set.

def validador_is(grafo: Grafo, propuesta: set, N: int) -> bool:
    if N != len(grafo):
        return False

    for v in propuesta:
        if v not in grafo:
            return False

    for v in propuesta:
        for w in grafo.adyacentes(v):
            if w in propuesta:
                return False

    return True

# Complejidad Temporal: O(V + E)

"""
Reducción Propuesta para N-Reinas <=p Independent Set:

Sea G un grafo con NxN vertices, tal que en cada vertice exista una arista a los lugares que puede ir
la reina desde allá.

Entonces:
La instancia de N-Reinas tiene una solución válida <==> En el grafo G hay un Independent Set de N vertices
"""

"""
Demostración 'La instancia de N-Reinas tiene una solución válida -> En el grafo G hay un Independent Set de N vertices'

Por método directo, tomamos la hipotesis como verdadera. Entonces, si logramos colocar en el tablero una
cantidad N de reinas, esto implica que no hay forma que desde ningún casillero donde hay una reina se pueda
llegar al casillero de otra reina. A nivel del grafo G, si colocamos en un vertice una reina, necesariamente
no vamos a poder llegar desde dicho vertice a otra reina mediante una sola arista, es decir, estas reinas
forman parte del mismo Independent Set.
"""

"""
Demostración 'En el grafo G hay un Independent Set de N vertices -> La instancia de N-Reinas tiene una solución válida'

Por método directo, si en el grafo G hay un Independent Set de N vertices, y en cada uno de esos N vertices
colocamos una reina, luego, en nuestro tablero de NxN, necesariamente va a existir la misma asignación
de lugares para dichas reinas. Debido a este conjunto de vertices con reinas conforman un Independent Set,
ninguna reina en el tablero se va a poder comer con otra, obteniendo una solución válida para la instancia
de N reinas.
"""

"""
Conclusión:

Habiendo implementado un validador polinomial para Independent Set y demostrando que N-Reinas <=p Ind. Set,
queda demostrado que Independent Set es NP-Completo.
"""
