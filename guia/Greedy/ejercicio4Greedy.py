"""
Dada un aula/sala donde se pueden dar charlas. Las charlas tienen horario de inicio y fin.
Implementar un algoritmo Greedy que reciba el arreglo de los horarios de las charlas,
representando en tuplas los horarios de inicios de las charlas, y sus horarios de fin, e
indique cuáles son las charlas a dar para maximizar la cantidad total de charlas.
Indicar y justificar la complejidad del algoritmo implementado.
"""
def maximizar_charlas(charlas: list[tuple[int, int]]) -> list[tuple[int, int]]:
    ordenadas_fin = sorted(charlas, key=lambda x: x[1])
    charlas_posibles = [ordenadas_fin[0]]

    for i in range(1, len(ordenadas_fin)):
        candidato = ordenadas_fin[i]
        actual = charlas_posibles[-1]
        
        if no_hay_interseccion_entre(candidato, actual):
            charlas_posibles.append(candidato)

    return charlas_posibles

def no_hay_interseccion_entre(candidato, actual):
    # NO hay interseccion cuando inicio_candidato > fin_actual
    return candidato[0] >= actual[1]

if __name__ == "__main__":
    charlas = [(10,12),(11,13), (12, 13), (15, 22), (16, 17), (20, 22), (23, 24)]
    print(maximizar_charlas(charlas))