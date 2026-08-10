SIZE_TABLERO = 6

def camino_caballo(tablero: list[list[int]]) -> list[list[int]]:
    # Devuelvo lista con orden de recorrido
    combinaciones_x = [1,2,1,2,-1,-2,-1,-2]
    combinaciones_y = [2,1,-2,-1,2,1,-2,-1]
    tablero[0][0] = 0

    if _camino_caballo(tablero, 0, 0, 1, combinaciones_x, combinaciones_y):
        return tablero

    return [[-1]]

def casillero_valido(tablero, i, j):
    return True if i >= 0 and j >= 0 and j < SIZE_TABLERO and i < SIZE_TABLERO and tablero[i][j] == -1 else False
    # Devuelve True si i y j están dentro del tablero ( (0,0) <= (i,j) <= (7,7) ) y está libre el lugar.

def _camino_caballo(tablero, i, j, cnt, combinaciones_x, combinaciones_y):
    if cnt == SIZE_TABLERO * SIZE_TABLERO:
        return True  # si ya se visito todo el tablero, chau

    for w in range(len(combinaciones_x)):
        x, y = combinaciones_x[w] + i, combinaciones_y[w] + j

        if casillero_valido(tablero, x, y):
            tablero[x][y] = cnt

            if _camino_caballo(tablero,x, y, cnt+1, combinaciones_x, combinaciones_y):
                return True

            tablero[x][y] = -1
        
    return False

"""
En la función wrapper guardo todas las combinacones que 
puedo hacer tanto en el eje x como y.
Luego, devolvemos el tablero con los movimientos si se devuelve
True al llamar a _camino_caballo. Sino, None.

En _camino_caballo: si cnt (el contador de movimientos) es igual
a la cantidad de movimientos a realizar, realizamos una poda, ya
que no hay mas nada que hacer.
Luego, obtenemos todos los posibles desplazamientos a hacer
desde el punto (i, j) en el que estamos. Si es un desplazamiento
valido, lo marcamos en el tablero, llamamos recursivamente y hacemos backtrack.
"""

# Complejidad O(2^n), siendo 'n' la cantidad de filas o columnas
# del tablero.
    

if __name__ == "__main__":
    # -1 si no esta visitado y otro valor si fue visitado
    tablero_ajedrez = [[-1] * SIZE_TABLERO for _ in range(SIZE_TABLERO)]
    for fila in camino_caballo(tablero_ajedrez):
        print(fila)
