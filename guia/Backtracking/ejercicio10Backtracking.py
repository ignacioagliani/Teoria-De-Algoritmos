"""
Implementar un algoritmo tipo Backtracking que reciba una cantidad de dados n y una suma s.
La función debe devolver todas las tiradas posibles de n dados cuya suma es s. Por ejemplo, 
con n=2 y s=7, debe devolver [[1, 6], [2, 5], [3, 4], [4, 3], [5, 2], [6, 1]]. ¿De qué
complejidad es el algoritmo en tiempo? ¿Y en espacio?
"""

def combinaciones_dados(n: int, s: int) -> list[list[int, int]]:
    resultado = []
    combinaciones_dados_rec(0,s,[],resultado,n)
    return resultado

def combinaciones_dados_rec(nro_dado_actual, objetivo, resultado_parcial, resultado, cant_dados):
    if sum(resultado_parcial) > objetivo:
        return

    if nro_dado_actual == cant_dados:
        if sum(resultado_parcial) == objetivo:
            resultado.append(resultado_parcial[:])
        return

    for i in range(1, 7):
        if sum(resultado_parcial) + i > objetivo: return

        resultado_parcial.append(i)
        combinaciones_dados_rec(nro_dado_actual+1,objetivo,resultado_parcial, resultado, cant_dados)
        resultado_parcial.pop()

"""
Creamos una lista donde guardamos el resultado. Llamamos a la funcion
y devolvemos el resultado.

En la funcion recursiva, podamos cuando: la suma actual supera al objetivo y
cuando la cantidad de dados actuales es igual a la maxima cantidad
de dados usables. Luego, vamos iterando los distintos valores que
puede tomar un dado, si ese valor mas la suma parcial superan al objetivo,
podamos. En otro caso, guardamos ese valor en la suma parcial, llamamos
recursivamente y hacemos backtrack.
"""
    
# Complejidad Temporal: O(2^n); Complejidad Espacial: O()


if __name__ == "__main__":
    print(combinaciones_dados(2, 7))