# El problema de elección de caminos (Path Selection) pregunta: dado un grafo dirigido G y un set de pedidos P1,P2,...,Pc de caminos dentro de dicho grafo y un número k, ¿es posible seleccionar al menos k de esos caminos tales que ningún par de caminos seleccionados comparta ningún nodo? Demostrar que Path Selection es un problema NP-Completo. Ayuda: este problema tiene mucha semejanza con Independent Set.

# ¿Es Path Selection un problema que está en NP?
# Sí, porque existe un validador polinomial para este problema

def validador(G: Grafo, P: list[set], k: int, propuesta: list[set]) -> bool:
    if len(propuesta) < k:
        return False

    for camino in propuesta:
        if camino not in P:
            return False

    nodos_usados = set()
    for camino in propuesta:
        for nodo in camino:
            if nodo in nodos_usados or nodo not in G:
                return False

    return True

"""
Complejidad: sea 'c' la cantidad de pedidos y 'k' un número dado y 'l' la longitud de un camino propuesto.
Validar el tamaño de la propuesta -> O(1)
Validar que los caminos propuestos estén en el conjunto de caminos P -> O(c * k)
Validar que los nodos no se usen mas de una vez y estén en el grafo G -> O(k * l)

Entonces, la complejidad del validador es:

T(c, k, l) = O(1) + O(c * k) + O(k * l) = O(c*k + k*l); Efectivamente es polinomial
"""

"""
Reducción propuesta para demostrar Independent Set <=p Path Selection:

Entonces, recibimos una instancia arbitraria de independent set. Queremos ver si podemos transformar
polinomialmente a I.S para que 'la caja negra de Path Selection de desición' lo resuelva.

Llamemos G' a un grafo con las siguientes caracteristicas:
- Por cada arista (v, w) en G, agregamos en G' un nodo. Llamemosló nodo VW.
- En G', el nodo VW va a tener como adyacentes aquellos 'contengan' a V o a W. Por ejemplo, si hay dos
nodos: VW, VT, va a haber en G' una arista VW -> VT, formano un camino.

[Mejor mostrar dibujo]

Todas estas operaciones se pueden hacer en tiempo polinomial.

Proponemos: 'Existe un I.S de tamaño >= k en G <==> Existe en G' un Path Selection de tamaño >= k' '.
Con k = k'.

Demostración 'Existe un I.S de tamaño >= k en G -> Existe en G' un Path Selection de tamaño >= k' '

Tomemos la hipotesis como verdadera. Entonces, por definición de Independent Set, los vertices
que son parte de este conjunto no son adyacentes entre sí.

Gracias a cómo modelamos el grafo G', cada uno de los vertices de este grafo son caminos. Al tomar esos
caminos, ninguno debe tener algún vertice en común. En el caso que estos caminos tengan un vertice en
común, estaríamos ante una incongruencia, ya que esto implica que existe una arista en el grafo G entre
dos vertices que pertenecen al Independent Set, lo cual es absurdo.

Demostración 'Existe en G' un Path Selection de tamaño >= k' -> Existe un I.S de tamaño >= k en G'

Por método directo, tomemos que en G' hay un Path Selection de por lo menos k' caminos. Recordando
que los vertices de G' son pares de vertices en G, esto implica que disponer de por lo menos k' caminos
disjuntos en G' es equivalente a tener por lo menos 'k' pares de vertices unidos en G, y como los caminos
son disjuntos, ninguno de estos 'k' pares tienen un vertice en común. Dadas las características del
grafo G, no hay ninguna forma de no poder formar un conjunto de k vertices no adyacentes entre si (un
independent set de al menos k vertices).

Conclusión:
Habiendo dado un validador en tiempo polinomial para Path Selection y habiendo demostrado que
Independent Set <=p Path Selection, podemos afirmar que Path Selection es un problema NP-Completo.
"""
