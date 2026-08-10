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

"""
Funcionamiento: es una busqueda binaria; calculamos el medio. Si medio*medio da n,
devolvemos medio. En cambio, si medio * medio es mayor que n, eso implica que nos pasamos.
El numero es muy grande, de manera tal que descartamos el rango de números entre ese medio y fin.
En otro caso, medio * medio es muy pequeño, por lo que tenemos que descartar la mitad izquierda.
Si llega un punto que el indice de inicio supera al del fin, devolvemos ini - 1. Ejemplo de
ejecución para n = 10.

n = 10, ini = 0, fin = 10; 'medio' = 5. 5*5 = 25, pero es mayor a 10. Nos quedamos con la mitad izq.
n = 10, ini = 0, fin = 4;  'medio' = 2. 2*2 = 4, demasiado chico. Nos quedamos con el rango medio+1, fin.
n = 10, ini = 3, fin = 4;  'medio' = (3+4)//2 = 3, pero 3*3 = 9, menor que 10; vamos a la derecha.
n = 10, ini = 4, fin = 4;  vemos que ini == fin -> devolvemos ini-1 = 4-1 = 3


Es O(log n), ya que la ecuación de recurrencia es T(n) = T(n/2) + O(1), es decir, se van
descartando mitades del arreglo en cada ejecución, mientras se realizan operaiciones O(1).
"""

def main():
    print(f"Raiz de 10: {raiz(10)}")
    print(f"Raiz de 25: {raiz(25)}")
    print(f"Raiz de 35: {raiz(35)}")

main()