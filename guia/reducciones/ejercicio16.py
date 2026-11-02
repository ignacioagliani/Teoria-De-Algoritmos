"""
El Hitting-Set Problem se define de la siguiente forma: Dado un conjunto de elemento A de n elementos, m subconjuntos B1,B2,...,Bm de A (Bi⊆A ∀i), y un número k, ¿existe un subconjunto C⊆A con ∣C∣≤k tal que C tenga al menos un elemento de cada BiBi​ (es decir, C∩Bi≠∅C∩Bi​=∅)?

Demostrar que el Hitting-Set Problem es un problema NP-Completo.
"""

# Primero, veamos que Hitting-Set pertenece a NP, ya que, dada una instancia de este problema, se
# puede validar en tiempo polinomial su validez.

def validador_hitting_set(C: set, B: list[set], A: list[int], k: int) -> bool:
    if len(C) > k:
        return False

    for elemento in C:
        if elemento not in A:
            return False

    for subconjunto in B:
        if len(C & subconjunto) == 0:
            return False
    
    return True

# Complejidad Temporal: O(n * m)

"""
Reducción Propuesta para Dominating-Set <=p Hitting-Set:

Partiendo de una instancia de Dominating Set, necesitamos armar:

- Un conjunto A, que van a ser los vertices del grafo.

- Subconjuntos B1, B2, ..., Bn, que van a estar compuestos por un vertice y todos los adyacentes que domina.

- Un conjunto C que representa un Dominating Set.

Entonces,

Existe un Dominating Set de tamaño a lo sumo k en G <==> Existe un C de tamaño a lo sumo k que hittea todos los Bi.
"""

"""
Demostración 'Existe un Dominating Set de tamaño a lo sumo k en G -> Existe un C de tamaño a lo sumo k que hittea todos los Bi':

Por método directo, decimos que un vertice y sus adyacentes corresponden a un Bi del Hitting-Set. Entonces, si
contamos con un set dominante de G, estamos teniendo también un conjunto el cual contiene algún elemento de cada
Bi, lo cual es lo mismo que decir un Hitting-Set.
"""

"""
Demostración 'Existe un C de tamaño a lo sumo k que hittea todos los Bi -> Existe un Dominating Set de tamaño a lo sumo k en G':

Por método directo, supongamos que tenemos un conjunto C que hittea algún elemento de cada subset. En nuestro grafo,
podemos ver que ese conjunto C es un Dominating-Set, ya que cada uno de sus elementos son parte de uno o más
subconjuntos. 
"""

# Conclusión: habiendo implementado un validador polinomial para Hitting-Set y habiendo demostrado que 
# Dominating-Set <=p Hitting-Set, queda demostrado que Hitting-Set es NP-Completo.
