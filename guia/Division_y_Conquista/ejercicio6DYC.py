"""
Consideramos que a = (a_1 + a_0) y b = (b_1 + b_0).
Luego, a * b = (a_1 + a_0) * (b_1 + b_0)
Aplicando la propiedad distributiva: a * b = (a_1 + a_0) * (b_1 + b_0) = a_1 b_1 + a_1 b_0 + a_0 b_1 + a_0 b_0
"""

BASE = 10 # Base es la base en la que está el número. En este caso, en base 10.

NUMERO_CHICO = 10

def cantidad_digitos(n: int) -> int:
    return len(str(n))

def separar_numero(n: int, d: int) -> tuple[int, int]:
    izq = n // (BASE ** d)
    der = n % (BASE ** d)
    return izq, der

def multiplicar(a: int, b: int) -> int:
    if a < NUMERO_CHICO and b < NUMERO_CHICO:
        return a * b

    cant_digitos = max(cantidad_digitos(a), cantidad_digitos(b))
    mitad = cant_digitos // 2

    a1, a0 = separar_numero(a, mitad)
    b1, b0 = separar_numero(b, mitad)

    a0b0 = multiplicar(a0, b0)
    a1b1 = multiplicar(a1, b1)
    p = multiplicar(a1 + a0, b1 + b0)

    return a1b1 * (BASE ** (mitad*2)) + ((p - a0b0 - a1b1) * (BASE ** mitad)) + a0b0

# Ecuación de Recurrencia: T(n) = 3 T(n/2) + O(n).
# Complejidad Temporal: O(n ^ log_2(3)) Aprox O(n ^ 1,6)

def main():
    print(multiplicar(12345,222222))
    
main()