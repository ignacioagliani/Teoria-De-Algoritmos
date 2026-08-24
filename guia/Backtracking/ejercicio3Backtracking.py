"""
Dado un tablero de ajedrez nxn, implementar un algoritmo por backtracking que ubique (si es
posible) a n reinas de tal manera que ninguna pueda comerse con ninguna.
"""
def reinas(n):
    tablero = [[0 for _ in range(n)] for _ in range(n)]
    _reinas(tablero, 0, n)
    return tablero

def _reinas(tablero, fila, n):
    if fila == n:
        return True

    for c in range(n):
        tablero[fila][c] = 1

        if posicion_es_valida(tablero, fila, c, n):

            if _reinas(tablero, fila + 1, n):
                return True

        tablero[fila][c] = 0

    return False
    
def posicion_es_valida(tablero, fila, col, n): 
    for f in range(fila):
        for c in range(n):
            if tablero[f][c] == 1:
                if c == col: return False # Comparten columna
                if abs(fila - f) == abs(col - c): return False # Checkear Diagonal
    return True

if __name__ == "__main__":
    print(reinas(10))
