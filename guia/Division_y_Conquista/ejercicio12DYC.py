"""
Tenemos un arreglo de tamaño 2n de la forma {C1, C2, C3, … Cn, D1, D2, D3, … Dn}, tal que la
cantidad total de elementos del arreglo es potencia de 2 (por ende, n también lo es).
Implementar un algoritmo de División y Conquista que modifique el arreglo de tal forma que
quede con la forma {C1, D1, C2, D2, C3, D3, …, Cn, Dn}, sin utilizar espacio adicional
(obviando el utilizado por la recursividad). Indicar y justificar su complejidad temporal.

Pista: Pensar primero cómo habría que hacer si el arreglo tuviera 4 elementos ({C1, C2, D1, D2}).
Luego, pensar a partir de allí el caso de 8 elementos, etc… para encontrar el patrón.
"""
def acomodar_arreglo(arr: list, ini: int, fin: int) -> None:
    if fin - ini == 2:
        # len = fin - ini = 2
        return

    un_cuarto = (fin - ini) // 4

    swap(arr, ini + un_cuarto, ini + (2 * un_cuarto), ini + (2 * un_cuarto), ini + (3 * un_cuarto))
    # Ahora el arreglo queda [  c_bajas | d_bajas  | c_altas  | d_altas  ]

    acomodar_arreglo(arr, ini, ini + (fin - ini) // 2) # Llamamos para las dos mitades
    acomodar_arreglo(arr, ini + (fin - ini) // 2, fin)

    # c_bajas = arr[0:un_cuarto]     ---------> Esto no se puede hacer, ya que crea espacio adicional
    # c_altas = arr[un_cuarto:2 * un_cuarto]
    # d_bajas = arr[2 * un_cuarto:3 * un_cuarto]
    # d_altas = arr[3 * un_cuarto:]

def swap(arr, ini_C, fin_C, ini_D, fin_D):
    # O(n)
    for i in range(fin_C - ini_C):
        arr[ini_C + i], arr[ini_D + i] = arr[ini_D + i], arr[ini_C + i]

# Ecuación de Recurrencia: T(n) = 2 * T(n/2) + O(n) -> O(n log n)

if __name__ == "__main__":
    arr = ["C1", "C2", "C3", "C4", "D1", "D2", "D3", "D4"]
    print("Antes de llamar a la función --> " + str(arr))
    acomodar_arreglo(arr, 0, len(arr))
    print("Después de llamar a la función --> " + str(arr))
