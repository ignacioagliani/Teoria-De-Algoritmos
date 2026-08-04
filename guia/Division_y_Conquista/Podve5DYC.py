"""
Dado un vector A de “n” números enteros (tanto positivos como negativos) queremos
obtener el subvector cuya suma de elementos sea mayor a la suma de cualquier otro
subvector en A. Ejemplo: Array: [-2, -5, 6, -2, -3, 1, 5, -6]. Solución: [6, -2, -3, 1, 5]. Resolver
el problema de subarreglo de suma máxima por división y conquista.
"""
def devolver_mayor_subarreglo(arreglo: list[int]) -> list[int]:
    if len(arreglo) < 2: return arreglo
    indice_inicio, indice_fin, suma = obtener_mayor_subarreglo(arreglo, 0, len(arreglo) - 1)
    return arreglo[indice_inicio:indice_fin + 1]

def obtener_mayor_subarreglo(arreglo: list[int], ini: int, fin: int) -> tuple[int, int, int]:
    # Caso Base
    if ini == fin:
        return ini, fin, arreglo[ini]

    # División
    n = (ini + fin) // 2
    idx_ini_izq, idx_fin_izq, suma_izq = obtener_mayor_subarreglo(arreglo, ini, n)
    idx_ini_der, idx_fin_der, suma_der = obtener_mayor_subarreglo(arreglo, n+1, fin)
    idx_ini_cruz, idx_fin_cruz, suma_cruz = maximo_cruzado(arreglo, ini, n, fin)

    if suma_izq > suma_der and suma_izq > suma_cruz: return idx_ini_izq, idx_fin_izq, suma_izq
    if suma_der > suma_izq and suma_der > suma_cruz: return idx_ini_der, idx_fin_der, suma_der
    else: return idx_ini_cruz, idx_fin_cruz, suma_cruz
    
def maximo_cruzado(arreglo: list[int], ini: int, medio: int, fin: int) -> list[int]:
    suma_izq = 0
    mejor_suma_izq = -float("inf")
    inicio_izq = medio

    for i in range(medio,ini - 1, -1):
        suma_izq += arreglo[i]
        if suma_izq > mejor_suma_izq:
            inicio_izq = i
            mejor_suma_izq = suma_izq

    suma_der = 0
    mejor_suma_der = -float("inf")
    inicio_der = medio + 1
    for i in range(medio + 1, fin + 1):
        suma_der += arreglo[i]
        if suma_der > mejor_suma_der:
            inicio_der = i
            mejor_suma_der = suma_der

    return inicio_izq, inicio_der, mejor_suma_izq + mejor_suma_der

# Ecuación de recurrencia: T(n) = 2T(n/2) + O(n) -> Complejidad Temporal O(n log n).

def main():
    test = [-2, -5, 6, -2, -3, 1, 5, -6]
    print(devolver_mayor_subarreglo(test))

main()