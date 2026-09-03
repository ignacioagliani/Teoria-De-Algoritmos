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
def ordenar(lista):
    if len(lista) == 1:
        return lista[0]

    n = len(lista) // 2
    izq = ordenar(lista[:n])
    der = ordenar(lista[n:])

    return merge(izq, der)

def merge(lista1, lista2):
    ordenado = []
    i, j = 0, 0

    while i < len(lista1) and j < len(lista2):
        if lista1[i] < lista2[j]:
            ordenado.append(lista1[i])
            i += 1
        else:
            ordenado.append(lista2[j])
            j += 1

    ordenado.extend(lista1[i:])
    ordenado.extend(lista2[j:])

    return ordenado

# Fibo en log n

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


if __name__ == "__main__":
    fn, fn1 = fibonacci_logn(10)
    print(fn)


