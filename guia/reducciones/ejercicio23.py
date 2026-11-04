"""
El problema de Separación en R Cliques (SRC) se enuncia como: Dado un grafo, y un valor entero RR, ¿se pueden separar todos los vértices del gráfo en a lo sumo RR cliques? (cada clique puede tener una cantidad diferente de vértices). De una manera más formal, se puede enunciar: ¿existen S1,S1,...,SkS1​,S1​,...,Sk​, subconjuntos disjuntos del conjunto de vértices VV tal que ⋃iSi=V⋃i​Si​=V, k≤Rk≤R, y que que cada subgrafo correspondiente a los SiSi​ sea un clique (subgrafo completo)?

Demostrar que el problema de Separación en R Cliques es un problema NP-Completo. Para esto, recomendamos recordar que el problema de coloreo es un problema NP-Completo. También, recomendamos recordar cómo fue que demostramos en clase que K-Clique es un problema NP-Completo (fue con la ayuda de Independent Set).
"""

# ¿SRC está en NP?
# Sí, pues existe un validador que, en tiempo polinomial, nos dice si la separación en R cliques es válida.

def validador(grafo, R, solucion_cliques):
    if len(solucion_cliques) > R:
        return False

    set_vertices_clique = set()
    for clique in solucion_cliques:

        if not es_clique(clique):
            return False
        
        set_vertices_clique.update(clique.obtener_vertices())

    return set(grafo.obtener_vertices) == set_vertices_clique

def es_clique(clique):
    for v in clique:
        for w in clique:

            if v == w: continue
            if not clique.estan_unidas(v, w): return False

    return True
# Complejidad: O(R * V^2)

"""
Reducción propuesta para Coloreo <=p SRC:

Sean C1, C2, ..., Cr los R cliques en los cuales podemos separar el grafo.

Sea G' un nuevo grafo tal que:
- Los vertices de G' van a ser uno por cada clique C1, C2, ..., Cr.
- Las aristas van a ser las aristas que unen a C1 con C2, C3 con Cr.

[Mejor mostrar dibujo]

'El grafo G se puede separar en a lo sumo R cliques <==> el grafo G' tiene un coloreo de a lo sumo R colores'
"""

"""
Demostración 'El grafo G se puede separar en a lo sumo R cliques -> el grafo G' tiene un coloreo de a lo sumo R colores'.

Por método directo, supongamos la hipotesis verdadera. Entonces, en el grafo G' van a existir un total de R
vertices (uno por clique). Entonces, si disponemos de una cantidad R de colores para pintar a nuestro grafo
G', sin importar las adyacencias de G', siempre vamos a disponer de la cantidad de colores suficientes para
colorear todos los vertices. En el peor caso, tendríamos que pintar a cada vertice de un color diferente.
"""

"""
Demostración 'El grafo G' tiene un coloreo de a lo sumo R colores -> el grafo G se puede separar en a lo sumo R cliques'.

Por método directo, tomemos como verdadero el hecho que G' tiene un coloreo de a lo sumo R colores. Luego, por
propiedades del grafo, existen (en el peor caso) una cantidad R de colores (también hay R vertices). Entonces,
si a cada uno de estos vertices los separamos en cliques triviales de un solo vertice, podemos apreciar que
conseguimos una separación válida en V1, V2, ..., Vr cliques del grafo G'. Por lo tanto, como cada uno de los
V1, V2, ..., Vr vertices representan un clique del grafo G, esto implica haber podido separar al grafo G en
a lo sumo R cliques.
"""

"""
Conclusión:

Habiendo demostrado que SRC está en NP y que Coloreo <=p SRC, hemos demostrado que SRC
es un problema NP-Completo.
"""
