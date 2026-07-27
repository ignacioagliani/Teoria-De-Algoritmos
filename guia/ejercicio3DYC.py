"""
Implementar un algoritmo que, por división y conquista, permita obtener la parte entera
de la raíz cuadrada de un número n, en tiempo O(log n). Por ejemplo, para n=10 debe devolver
3, y para n=25 debe devolver 5. Justificar la complejidad del algoritmo.
"""
def raiz(n: int) -> int:
    if n < 0:
        raise ValueError("No se puede en R")
    return _raiz(n, 0, n)

def _raiz(n: int, ini: int, fin: int) -> int:
    if ini >= fin:
        return ini - 1

    medio = (ini + fin) // 2

    if medio * medio == n:
        return medio
    
    if medio * medio > n:
        return _raiz(n, ini, medio-1)

    return _raiz(n, medio+1, fin)

def main():
    print(f"Raiz de 10: {raiz(10)}")
    print(f"Raiz de 25: {raiz(25)}")
    print(f"Raiz de 35: {raiz(35)}")

main()