"""
Implementar un algoritmo que, utilizando programación dinámica, obtenga el valor del n-ésimo número de fibonacci. Indicar y justificar la complejidad del algoritmo implementado. Definición:

n = 0 --> Debe devolver 1
n = 1 --> Debe devolver 1
n --> Debe devolver la suma entre los dos anteriores números de fibonacci (los fibonacci n-2 y n-1)
"""
def fibonacci(n):
    if n == 0: return 1
    if n == 1: return 1

    anterior = 1
    actual = 1
    fibo = 0

    for _ in range(2, n + 1):
        fibo = anterior + actual

        guardado = actual
        anterior = guardado
        actual = fibo

    return fibo

# Ecuacion  de recurrencia: Fib(n) = Fib(n - 1) + Fib(n - 2), Fib(0) = Fib(1) = 1  

# Complejidad Temporal: O(n).

if __name__ == "__main__":
    n = 19
    print("Fib(" + str(n) + ") = " + str(fibonacci(n)))
