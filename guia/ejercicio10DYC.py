# Mas de la mitad en O(n)

def mas_mitad(arr: list) -> bool:
    if len(arr) < 2: return True
    return True if _mas_mitad(arr) is not None else False

def _mas_mitad(arr: list) -> int:
    if len(arr) == 1:
        return arr[0]

    parejas = []
    for i in range(0, len(arr) - 1, 2):
        if arr[i] == arr[i + 1]: parejas.append(arr[i])

    candidato = _mas_mitad(parejas) if parejas != [] else None

    if candidato is not None and arr.count(candidato) > len(arr) // 2: return candidato
    if len(arr) % 2 != 0 and arr.count(arr[-1]) > len(arr) // 2: return candidato

    return None

# Ecuación de Recurrencia: T(n) = T(n/2) + O(n)
"""
Explicación: se parte del hecho de que si un elemento se repite mas de la mitad de las veces,
va a estar contiguo a otro igual (si la longitud es par).
Caso longitud par: se van armando un arreglo, el cual se completa si hay dos elementos contiguos
iguales. Por ejemplo: [1, 1, 3, 1, 4, 1] -> [ 1 ]. Si el candidato está mas de la mitad de las veces, se devuelve.
Caso impar y sin candidatos: el unico candidato puede ser el ultimo. Por ejemplo: [1,2,1,2,1].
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
    print(mas_mitad([1,1,1,1,2]))
main()
