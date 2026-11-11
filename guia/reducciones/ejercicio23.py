"""
El problema de Separación en R Cliques (SRC) se enuncia como: Dado un grafo, y un valor entero RR, ¿se pueden separar todos los vértices del gráfo en a lo sumo RR cliques? (cada clique puede tener una cantidad diferente de vértices). De una manera más formal, se puede enunciar: ¿existen S1,S1,...,SkS1​,S1​,...,Sk​, subconjuntos disjuntos del conjunto de vértices VV tal que ⋃iSi=V⋃>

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

        for v in clique:
                if v not in grafo: return False

        set_vertices_clique.update(clique.obtener_vertices())

    return set(grafo.obtener_vertices) == set_vertices_clique

def es_clique(clique):
    for v in clique:
        for w in clique:

            if v == w: continue
            if not clique.estan_unidas(v, w): return False

    return True
# Complejidad: O(V^2)

"""
Reducción propuesta para Coloreo <=p SRC:

Entonces, recibimos una instancia arbitraria de K-Coloreo. Queremos ver si el grafo es K-Coloreable. Tratamos de llevar a K-Coloreo para que "la caja negra de SRC" lo resuelva.

Entonces, tomando el complemento del grafo (esto se hace en tiempo polinomial), proponemos

'Un grafo es K-Coloreable <==> El grafo complemento se puede separar en R Cliques'

Con K = R.

Demostración 'Un grafo es K-Coloreable -> El grafo complemento se puede separar en R cliques'

Por método directo, asumamos que la hipotesis es cierta y el grafo es
K-Coloreable. Entonces, como cada uno de los vertices de un color determinado
no van a estar unidos en el grafo original, esto nos garantiza que, al tomar el
complemento, estos sí van a estar unidos en el grafo complemento, formando
un clique.

Además, la existencia de K colores implica entonces que serán R cliques 
con K=R.

Demostración 'El grafo complemento se puede separar en R cliques-> Un grafo es K-Coloreable'

Por método directo, tomemos que el grafo complemento se puede separar
en R cliques. Si a cada uno de estos R cliques los pintamos de R
colores diferentes y le tomamos complemento al grafo, como el complemento
de un grafo complemento nos devuelve el grafo original, entonces, en el
grafo original estos vertices del mismo color que estaban unidos, ahora no
lo estarán. Como se garantiza que ningún vertice del mismo color va a estar 
unido, estamos obteniendo un K-Coloreo.

De nuevo, esto implica que la cantidad R de cliques sea igual a la cantidad K de colores.
"""

"""
Conclusión:

Habiendo demostrado que SRC está en NP y que Coloreo <=p SRC, hemos demostrado que SRC
es un problema NP-Completo.
"""
