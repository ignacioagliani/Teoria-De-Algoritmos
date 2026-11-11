"""
La FIFA ha visto la cantidad de dinero que pudo embolsar gracias a partidos nunca antes vistos como “Argentina - Cabo Verde”, “Austria - Jordania”, “Alemania - Curaçao” o “Uzbekistán - Congo”. A partir de ello quiere ver si es posible hacer un torneo de inéditos: una liga entre equipos que nunca hayan jugado entre sí partidos oficiales, ninguno contra ninguno, así pueden jugar todos entre sí. Por ejemplo, Argentina y Noruega nunca jugaron un partido oficial entre sí.
Podemos enunciar al problema de Recaudación de la FIFA como: “Dado un conjunto de n equipos y la información de qué equipo jugó con cuál otro y cuántas veces (por ejemplo, en un diccionario) y un valor k, ¿es posible elegir al menos k equipos que no hayan jugado nunca entre sí para que jueguen un torneo?”
"""

# ¿El problema de la FIFA está en NP?
# Sí, porque una solución se puede validar en tiempo polinomial
def validador_fifa(todos_los_equipos, equipos: dict, k: int, propuesta: set) -> bool:
    # equipos = {(equipo1, equipo2): cant. veces que jugaron}
    if len(propuesta) < k:
        return False

    for e in propuesta:
        if e not in todos_los_equipos:
            return False

    for e1 in propuesta:
        for e2 in propuesta:
            if e1 == e2: continue
            if equipos.get((e1, e2), 0) > 0 or equipos.get((e2, e1), 0) > 0:
                return False

    return True

# Complejidad: O(k²)

"""
Propuesta para reducir K-Clique <=p FIFA:

Sabemos que K-Clique es un problema NP-Completo.

Disponemos de una 'caja negra' que resuelve el problema de la FIFA.

Contamos con una instancia arbitraria de K-Clique, es decir, de un grafo G y un entero K. No sabemos si G tiene un K-Clique, es lo que queremos averiguar usando la caja negra de la FIFA.

Podemos pensar el grafo G tienendo como vertices a los equipos y las aristas van a unir a aquellos equipos que NO jugaron al menos un partido.

Tambien definimos un diccionario a partir de G, recorriendo todo el grafo y marcando en un diccionario 1 si dos equipos jugaron (no hay arista en G) o 0 si no jugaron (hay arista en G). Esto es polinomial (cuadrático).

De manera tal que, si en G hay una arista (u,v), los equipos no jugaron y si jugaron, no hay arista. Esto hace que efectivamente en el diccionario se marca un 1 para los pares de equipos que jugaron y 0 aquellos que no. 

Enunciamos que:
'Existe un K-Clique en G <==> es posible elegir al menos k equipos que no hayan jugado nunca entre sí '

Demostración 'Existe un K-Clique en G -> es posible elegir al menos k equipos que no hayan jugado nunca entre sí '

Demostración 'Es posible elegir al menos k equipos que no hayan jugado nunca entre sí -> Existe un K-Clique en G '

"""
