"""
Implementar un algoritmo que, utilizando programación dinámica, obtenga el valor del n-ésimo número de fibonacci. Indicar y justificar la complejidad del algoritmo implementado. Definición:

n = 0 --> Debe devolver 1
n = 1 --> Debe devolver 1
n --> Debe devolver la suma entre los dos anteriores números de fibonacci (los fibonacci n-2 y n-1)
"""
def fibonacci_dinamico(n: int) -> int:
    if n == 0 or n == 1: return 1

    anterior = 0
    actual = 1

    for i in range(1, n+1):
        nuevo = actual + anterior
        anterior = actual
        actual = nuevo

    return actual

# Ecuacion  de recurrencia: Fib(n) = Fib(n - 1) + Fib(n - 2), Fib(0) = Fib(1) = 1  

# Complejidad Temporal: O(n).

if __name__ == "__main__":
    n = 19
    print("Fib(" + str(n) + ") = " + str(fibonacci_dinamico(n)))
