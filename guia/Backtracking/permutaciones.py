# Ejercicio que saqué de un short de YouTube, pero vi que el tipo que lo resolvió
# lo hizo para el recontra ojete.

# Link: https://www.youtube.com/shorts/aP3YATiM09g

# Dado un arreglo, devolver todas las posibles permutaciones que se pueden hacer.

def todas_permutaciones(arr):
    return todas_permutaciones_rec(arr, 0, [None for _ in range(len(arr))], [], [False for _ in range(len(arr))])

def todas_permutaciones_rec(arr, i, parcial, todas, pos_usadas):
    if i == len(arr):
        todas.append(parcial.copy())
        return todas

    for k in range(len(arr)):
        if not pos_usadas[k]:
            parcial[i] = arr[k]
            pos_usadas[k] = True
            todas_permutaciones_rec(arr, i + 1, parcial, todas, pos_usadas)
            pos_usadas[k] = False
            parcial[i] = None

    return todas

if __name__ == "__main__":
    print(todas_permutaciones([1,2,2]))
