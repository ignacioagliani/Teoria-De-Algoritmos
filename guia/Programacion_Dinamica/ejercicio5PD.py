"""
Dado un laberinto representado por una grilla, queremos calcular la ganancia máxima que existe
desde la posición (0,0) hasta la posición NxM. Los movimientos permitidos son, desde la esquina
superior izquierda (el (0,0)), nos podemos mover hacia abajo o hacia la derecha. Pasar por un
casillero determinado (i,j) nos da una ganancia de V_i,j. Implementar un algoritmo que,
por programación dinámica, obtenga la máxima ganancia a través del laberinto. Hacer una
reconstrucción del camino que se debe transitar. Indicar y justificar la complejidad del
algoritmo implementado. Si hay algunos lugares por los que no podemos pasar (obstáculos),
¿cómo se debe modificar para resolver el mismo problema?
"""
#                                         ir derecha: V_i,j+1 + Opt(x - 1)
#                                       /
# Ecuación de Recurrencia: Opt(x) = max 
#                                       \
#                                         ir abajo: V_i+1,j + Opt(x - 1)

def laberinto(matriz: list[list[int]], i_final: int, j_final: int) -> tuple[int, list[tuple[int, int]]]:
    matriz_ganancias = [[0 for _ in range(len(matriz[0]))] for _ in range(len(matriz))]
    matriz_ganancias[0][0] = matriz[0][0]

    for j in range(1, len(matriz[0])):
        #Completo primer fila
        matriz_ganancias[0][j] = matriz[0][j] + matriz_ganancias[0][j - 1]

    for i in range(1, len(matriz)):
        #Completo primer columna
        matriz_ganancias[i][0] = matriz[i][0] + matriz_ganancias[i - 1][0]

    for i in range(1, len(matriz)):
        for j in range(1, len(matriz[0])):
            matriz_ganancias[i][j] = max(matriz[i][j] + matriz_ganancias[i][j - 1], matriz[i][j] + matriz_ganancias[i - 1][j])

    camino = []
    return matriz_ganancias[i_final][j_final], reconstruccion(camino, matriz_ganancias, i_final, j_final)

def reconstruccion(camino: list[tuple[int, int]], matriz_ganancia: list[list[int]], i: int, j: int) -> list[tuple[int,int]]:
    if i == 0 and j == 0:
        camino.insert(0, (0,0))
        return camino

    elif i == 0 and j != 0:
        camino.insert(0, (i, j))
        return reconstruccion(camino, matriz_ganancia, i, j - 1)

    elif j == 0 and i != 0:
        camino.insert(0, (i, j))
        return reconstruccion(camino, matriz_ganancia, i - 1, j)

    else:
        camino.insert(0, (i, j))
        if matriz_ganancia[i][j - 1] > matriz_ganancia[i - 1][j]:
            return reconstruccion(camino, matriz_ganancia, i, j - 1)
        else:
            return reconstruccion(camino, matriz_ganancia, i - 1, j)

# Complejidad Temporal: O(n * m), siendo 'n' la cantidad de filas de la matriz y 
# 'm' la cantidad de columna. Por cada elemento de la matriz se hacen operaciones
# O(1). Además, la reconstruccion cuesta O(n + m).

"""
Pregunta:
Si hay algunos lugares por los que no podemos pasar (obstáculos), ¿cómo se debe modificar para
resolver el mismo problema?

Respuesta:
Los casilleros con obstaculos tienen que tener el valor -float("inf"), de manera tal que ese
casillero nunca sea alcanzable por su bajo valor.
"""

if __name__ == "__main__":
    m = [[1,2,3,4],
         [4,3,2,1],
         [2,1,2,1]
         ]

    suma, camino = laberinto(m, 2, 3)
    print(f"{suma} | {camino}")
