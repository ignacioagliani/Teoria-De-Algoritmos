"""
Se tiene una matriz donde en cada celda hay submarinos, o no, y se quiere poner faros para
iluminarlos a todos. Implementar un algoritmo Greedy que dé la cantidad mínima de faros que se
necesitan para que todos los submarinos queden iluminados, siendo que cada faro ilumina su
celda y además todas las adyacentes (incluyendo las diagonales), y las directamente adyacentes
a estas (es decir, un “radio de 2 celdas”). Indicar y justificar la complejidad del algoritmo
implementado. ¿El algoritmo implementado da siempre la solución óptima? Justificar.
"""
def yellow_submarine(matriz: list[list[int]]) -> int:
    cnt_faros = 0
    celdas_iluminadas = set()

    for i in range(len(matriz)):
        for j in range(len(matriz[0])):
            if matriz[i][j] != 0:
                if tiene_faro(celdas_iluminadas, i, j):
                    continue

                ancho = len(matriz[0])
                alto = len(matriz)

                if se_pasa_fila_y_col(i, j, ancho, alto):
                    iluminar(celdas_iluminadas, alto - 1, ancho - 1)
                elif se_pasa_fila(i, alto):
                    iluminar(celdas_iluminadas, alto-1, j + 2)
                elif se_pasa_columna(j, ancho):
                    iluminar(celdas_iluminadas, i + 2, ancho-1)
                else:
                    iluminar(celdas_iluminadas, i + 2, j + 2)
                cnt_faros += 1
                    
    return cnt_faros

def tiene_faro(celdas_iluminadas: set, i: int, j: int):
    return True if (i, j) in celdas_iluminadas else False

def se_pasa_fila_y_col(i, j, ancho, alto):
    return se_pasa_fila(i, alto) and se_pasa_columna(j, ancho)

def iluminar(celdas: set, i: int, j: int):
    for x in range(i - 2, i + 3):
        for y in range(j - 2, j + 3):
            if x < 0 or y < 0:
                continue
            celdas.add((x,y))

def se_pasa_fila(i, alto):
    return i + 3 > alto

def se_pasa_columna(j, ancho):
    return j + 3 > ancho

# Complejidad Temporal: O(n * m)

if __name__ == "__main__":
    matriz = [
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 1, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 1, 1, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 1, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 1],
    ]

    # We all live in a yellow submarine!
    print(yellow_submarine(matriz)) # da 7 pero optimo es 4. De todas formas, esta bien
                                    # resulto, simplemente no se puede hallar optimo con greedy.
