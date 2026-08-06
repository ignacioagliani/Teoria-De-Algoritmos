"""
Se sabe que existe la equivalencia e=∑_{i=0}^{∞}1/n!, siendo e el número de Euler. Sabiendo
esto, podemos aproximar el valor de e sumando los primeros n términos de dicha serie.
Un algoritmo trivial puede obtener esto en O(n^2). Implementar un algoritmo que, utilizando
programación dinámica, permita obtener dicha aproximación en tiempo lineal.
"""

def e_dinamico(n: int) -> float:
    if n == 0: return 0

    e = 1
    factorial = 1

    for i in range(1, n):
        factorial *= i
        e += 1/(factorial)

    return e

if __name__ == "__main__":
    print(e_dinamico(100))