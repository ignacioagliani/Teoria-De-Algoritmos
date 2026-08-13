"""
Dada una escalera, y sabiendo que tenemos la capacidad de subir escalones de a 1 o 2 o 3 pasos,
encontrar, utilizando programación dinámica, cuántas formas diferentes hay de subir la escalera
hasta el paso n. Indicar y justificar la complejidad del algoritmo implementado.

Ejemplos: n = 0 –> Debe devolver 1 (no moverse)
          n = 1 –> Debe devolver 1 (paso de 1)
          n = 2 –> Debe devolver 2 (dos pasos de 1, o un paso de 2)
          n = 3 –> Debe devolver 4 (un paso de 3, o tres pasos de 1, o un paso de 2 y uno de 1, o un paso de 1 y un paso de 2)
          n = 4 –> Debe devolver 7
          n = 5 –> Debe devolver 13.
"""
def contar_diferentes_formas_escalera(n: int):
    if n == 0 or n == 1: return 1
    if n == 2: return 2
    if n == 3: return 4

    escalon_1 = 1  # 2
    escalon_2 = 2  # 4
    escalon_3 = 4  # 7

    for i in range(4, n):
        ex_escalon_3 = escalon_3
        escalon_3 += escalon_1 + escalon_2
        escalon_1 = escalon_2
        escalon_2 = ex_escalon_3

    return escalon_3 + escalon_2 + escalon_1

# Ecuacion de Recurrencia: F(n) = F(n-3) + F(n-2) + F(n-1)
# Complejidad Temporal: O(n).

if __name__ == "__main__":
    print(contar_diferentes_formas_escalera(19))
