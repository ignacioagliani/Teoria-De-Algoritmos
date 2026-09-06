"""
Implementar un algoritmo de división y conquista que reciba un arreglo de K arreglos/listas ordenadas, cada una de H elementos
(es decir, en total hay n = K*H elementos) y devuelva un arreglo con todos los elementos, ya ordenados. El algoritmo debe utilizar la
información del enunciado para considerarse aprobable. NO utilizar un heap para resolver el problema, se está evaluando división y
conquista.
Una vez implementado, puede que no sea posible utilizar el Teorema Maestro para calcular su complejidad. Explicar por qué es el caso.
Dar cuál sería la complejidad con una breve justificación (no es necesario hacer una demostración). En caso que tu implementación sí
permita calcular su complejidad con el Teorema Maestro, recomendamos revisar que esté bien hecho y, si lo está, dar su complejidad
dada por el teorema.
"""
def combinar(arr: list[list[int]]):
    if len(arr) == 1:
        return arr[0]

    mid = len(arr) // 2
    izq = combinar(arr[:mid])
    der = combinar(arr[mid:])

    return _combinar(izq, der)

def _combinar(izq, der):
    ordenado = []
    idx_izq = 0
    idx_der = 0

    while idx_izq < len(izq) and idx_der < len(der):
        if izq[idx_izq] < der[idx_der]:
            ordenado.append(izq[idx_izq])
            idx_izq += 1

        else:
            ordenado.append(der[idx_der])
            idx_der += 1

    ordenado.extend(izq[idx_izq:])
    ordenado.extend(der[idx_der:])
    return ordenado

def fibonacci_logn(n: int) -> tuple[int, int]:
    if n < 1:
        return 0, 1

    k = n // 2
    fk, fk1 = fibonacci_logn(k)

    if n % 2 == 0:
        # k = floor(n // 2) = floor(n + 1 // 2)

        # F(n) = F(k) * (2F(k + 1) - F(k))
        # F(n + 1) = F(k + 1)**2 + F(k)**2
        return fk * (2 * fk1 - fk), fk1 ** 2 + fk ** 2

    # k = floor( n // 2 ) = floor( n - 1 // 2 )
    # n = 2k + 1
    # n + 1 = 2k + 2 = 2(k + 1); m es par

    # F(n) = F(k + 1)**2 + F(k)**2
    # Formula par: F(n) = F(k) * (2F(k + 1) - F(k))
    # F(n + 1) = F(k + 1) * (2F(k + 2) - F(k + 1))
    # No tengo F(k + 2), pero usando la definicion F(k + 2) = F(k + 1) + F(k)
    # F(n + 1) = F(k + 1) * (2(F(k + 1) + F(k)) - F(k + 1))
    # F(n + 1) = F(k + 1) * (2 * F(k) + F(k + 1))
    return fk1 ** 2 + fk ** 2, fk1 * ( 2 * fk + fk1)

# 2
def cnt_caminos(matriz_ady, k):
    matriz_potenciada = elevar(matriz_ady, k)

    cnt_caminos = 0
    for i in range(len(matriz_potenciada)):
        for j in range(len(matriz_potenciada[0])):
            cnt_caminos += matriz_potenciada[i][j]

    return cnt_caminos

def elevar(matriz, k):
    if k == 0:
        return []# identidad 
    if k == 1:
        return matriz
    if k == 2:
        return multiplicar_matrices(matriz, matriz)

    matriz_pot = elevar(matriz, k // 2)

    if k % 2 == 0: return multiplicar_matrices(matriz_pot, matriz_pot)
    return multiplicar_matrices(multiplicar_matrices(matriz_pot, matriz_pot), matriz)

# Complejidad Temporal: O(log k * n^log_2(7))

def multiplicar_matrices(A, B):
    return 1 # Asumo que existe

# 3
class Nodo:
    def __init__(self, n: str,v: int, izq: Nodo, der: Nodo):
        self.nombre = n
        self.valor = v
        self.izq = izq
        self.der = der

def minimo_local(raiz: Nodo) -> str:
    return _minimo_local(raiz, True)

def _minimo_local(nodo: Nodo, padre_es_mayor: bool) -> str:
    if nodo.izq is None and nodo.der is None:
        if padre_es_mayor:
            return nodo.nombre
        return None

    if padre_es_mayor and nodo.valor < nodo.izq.valor and nodo.valor < nodo.der.valor:
        return nodo.nombre

    menor_nodo = nodo.izq if nodo.izq.valor < nodo.der.valor else nodo.der

    return _minimo_local(menor_nodo, nodo.valor > menor_nodo.valor)

"""
Sea 'n' la cantidad de nodos en el arbol.
La ecuación de recurrencia del algoritmo es: T(n) = T(n / 2) + O(1)
Esto se debe a que hay una llamada recursiva, la cual en cada llamada descarta la mitad
de los nodos del arbol. En cada llamada recursiva se hacen operaciones O(1).
Por Teorema Maestro, la complejidad es O(log n).
"""

# [1, 3, 4]
#  0  1  2
# [0, 1, 2, 3, 4, 5, 9]
#  0  1  2  3  4  5  6

def minimoExcluido(lista: list[int]) -> int:
    return _minimoExcluido(lista, 0, len(lista) - 1)

def _minimoExcluido(lista: list[int], ini: int, fin: int) -> int:
    if ini == fin:
        if ini == 0 and lista[ini] != 0: return 0
        if ini == len(lista) - 1 and lista[ini] == ini: return ini + 1
        return ini

    medio = (ini + fin) // 2
    if lista[medio] == medio:
        return _minimoExcluido(lista, medio + 1, fin)

    return _minimoExcluido(lista, ini, medio)

# T(n) = T(n / 2) + O(1) -> O(log n)

if __name__ == "__main__":
    print(combinar([[1,4],[2,6]]))
    fn, fn1 = fibonacci_logn(10)
    print(fn)

    print(minimoExcluido([0,1,2,3,4,5,66]))
