"""
Implementar un algoritmo tipo Backtracking que reciba una cantidad de dados nn y una suma ss.
La función debe devolver todas las tiradas posibles de nn dados cuya suma es ss. Por ejemplo, 
con n=2n=2 y s=7s=7, debe devolver [[1, 6], [2, 5], [3, 4], [4, 3], [5, 2], [6, 1]]. ¿De qué
complejidad es el algoritmo en tiempo? ¿Y en espacio?
"""

def combinaciones_dados(n: int, s: int) -> list[list[int, int]]:
    nro_dado_actual, objetivo, resultado_parcial, resultado, cant_dados = 0,s,[],[],n
    combinaciones_dados_rec(nro_dado_actual, objetivo, resultado_parcial, resultado, cant_dados)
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
    
# Complejidad Temporal: O(2^n)


if __name__ == "__main__":
    print(combinaciones_dados(2, 7))