def mas_mitad(arr: list) -> bool:
    if len(arr) < 2:
        return True

    n = len(arr) // 2

    candidato, cantApariciones = _mas_mitad(arr, 0, len(arr) - 1)

    return cantApariciones > n

def _mas_mitad(arr: list, ini: int, fin: int) -> tuple[any,int]:
    if fin  == ini:
        # Caso base: un solo elemento
        return arr[ini],1

    medio = (ini + fin) // 2
    
    canIzq, cantIzq = _mas_mitad(arr, ini, medio)
    canDer, cantDer = _mas_mitad(arr,medio + 1, fin)

    if canIzq == canDer: return canDer, cantIzq + cantDer

    cantIzq = sum(1 for x in range(ini, fin + 1) if arr[x] == canIzq)
    cantDer = sum(1 for x in range(ini, fin + 1) if arr[x] == canDer)

    return (canIzq, cantIzq) if cantIzq > cantDer else (canDer,cantDer)

"""
Funcionamiento:
Función wrapper 'mas_mitad': trivialmente, si la lista tiene un solo
elementos, devuelve True. Luego, se calcula la mitad de la cantidad
de los elementos en el arreglo. Se hace una llamada a una función de
complejidad O(n log n), la cual devuelve el candidato y la cantidad
de apariciones. Si la cantidad de apariciones es mayor al numero 'n'
calculado, devolvemos True.

Función recursiva '_mas_mitad':
Si hay un solo elemento en la lista, lo devolvemos. Tambien devolvemos 1.
Ahora llamamos recursivamente, obteniendo el candidato de la izquierda y el 
de la derecha, finjiendo demencia de que nuestro algoritmo funciona.
Si los cantidatos en ambos lados son iguales, devolvemos dicho candidato
y su cantidad de apariciones. En otro caso, calculamos cuantas veces
apareció a izquierda y derecha y devolvemos el candidato del lado con
mas apariciones. La el ciclo en la función sum() es O(n).

Ecuación de Recurrencia: T(n) = 2 T(n/2) + O(n); por teorema maestro,
esto es un O(n log n).
"""

def main():
    print(mas_mitad([]))
    print(mas_mitad([1]))
    print(mas_mitad([1,2]))
    print(mas_mitad([1,2,1]))
    print(mas_mitad([1,2,3,4]))
    print(mas_mitad([1,2,3]))
    print(mas_mitad([1,1,2,3, 1]))
    print(mas_mitad([1,1,2,2]))
main()
