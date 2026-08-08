def maximo_en_cruz(matriz, fila_ini, fila_fin, col_ini, col_fin) -> tuple[list[float, int, int],list[float, int, int]]:
    # Devuelve valor maxilo, fila, columna
    maximo_columna = [-float("inf"),-1,-1]
    maximo_fila = [-float("inf"),-1,-1]
    fila_medio = (fila_ini + fila_fin) // 2
    col_medio  = (col_ini + col_fin) // 2

    for i in range(fila_ini, fila_fin + 1):
        if matriz[i][col_medio] > maximo_columna[0]: maximo_columna = [matriz[i][col_medio],i,col_medio]

    for i in range(col_ini, col_fin + 1):
        if matriz[fila_medio][i] > maximo_fila[0]: maximo_fila = [matriz[fila_medio][i], fila_medio,i]

    return maximo_fila, maximo_columna

def maximo_local_rec(matriz, fila_ini, fila_fin, col_ini, col_fin):
    if fila_ini == fila_fin and col_ini == col_fin:
        return matriz[fila_ini][col_ini]
    
    max_fila, max_col = maximo_en_cruz(matriz, fila_ini, fila_fin, col_ini, col_fin)
    valor_max_fil, i_fil, j_fil = max_fila
    valor_max_col, i_col, j_col = max_col

    domina_arriba = i_fil-1 < 0 or valor_max_fil > matriz[i_fil-1][j_fil]
    domina_abajo = i_fil+1 >= len(matriz) or valor_max_fil > matriz[i_fil+1][j_fil]
    if domina_abajo and domina_arriba:
        return valor_max_fil

    domina_izquierda = j_col - 1 < 0 or valor_max_col > matriz[i_col][j_col-1]
    domina_derecha = j_col + 1 >= len(matriz[0]) or valor_max_col > matriz[i_col][j_col+1]
    if domina_izquierda and domina_derecha:
        return valor_max_col

    nuevo_ini_fil = 0
    nuevo_fin_fil = 0
    nuevo_ini_col = 0
    nuevo_fin_col = 0

    if col_ini == col_fin:
        nuevo_ini_col, nuevo_fin_col = col_ini, col_fin

    elif not domina_izquierda:
        nuevo_ini_col = col_ini
        nuevo_fin_col = j_col-1

    elif not domina_derecha:
        nuevo_ini_col = j_col + 1
        nuevo_fin_col = col_fin

    if fila_ini == fila_fin:
        nuevo_ini_fil, nuevo_fin_fil = fila_ini, fila_fin

    elif not domina_arriba:
        nuevo_ini_fil = fila_ini
        nuevo_fin_fil = i_fil-1

    elif not domina_abajo:
        nuevo_ini_fil = i_fil + 1
        nuevo_fin_fil = fila_fin

    return maximo_local_rec(matriz,nuevo_ini_fil,nuevo_fin_fil,nuevo_ini_col,nuevo_fin_col)

def maximo_local(matriz):
    return maximo_local_rec(matriz,0, len(matriz)-1, 0, len(matriz)-1)

"""
El algoritmo en palabras
"""


# Ecuación de Recurrencia: T(n) = T(n/2) + O(n)



if __name__ == "__main__":
    m1 = [
        [1000,8,1,9,7],
        [10,0,100,98,70],
        [101,81,11,91,71],
        [102,82,12,92,72],
        [103,83,13,93,73]
    ]

    m2 = [
        [5,6,7,8,9],
        [4,20,10,11,12],
        [3,2,1,13,14],
        [15,16,17,18,19],
        [21,22,23,24,25]
    ]

    print(maximo_local(m1))
    print(maximo_local(m2))