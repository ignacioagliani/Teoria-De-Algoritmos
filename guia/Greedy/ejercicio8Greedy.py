"""
Tenemos una mochila con una capacidad W. Hay elementos a guardar, cada uno tiene un valor, y
un peso que ocupa de la capacidad total. Queremos maximizar el valor de lo que llevamos sin
exceder la capacidad. Implementar un algoritmo Greedy que, reciba dos arreglos de valores y
pesos de los elementos, y devuelva qué elementos deben ser guardados para maximizar la
ganancia total. Indicar y justificar la complejidad del algoritmo implementado. ¿El
algoritmo implementado encuentra siempre la solución óptima? Justificar. ¿Por qué se trata
de un algoritmo Greedy? Justificar

¿Qué diferencias se perciben si en vez de tener que colocar los elementos completos, se pueden
fraccionar para nuestra conveniencia?
"""
def mochila_greedy(W, valores:list[int], pesos:list[int]) -> list:
    lista_relacion = [(valores[i]/pesos[i], valores[i], pesos[i]) for i in range(len(pesos))]
    relacion_mayor_a_menor = sorted(lista_relacion, key=lambda x: x[0], reverse=True)
    mochila = []
    peso_acumulado = 0

    for elemento in relacion_mayor_a_menor:
        relacion, valor, peso = elemento
        if peso_acumulado + peso <= W:
            mochila.append(elemento)
            peso_acumulado += peso

    return mochila

if __name__ == "__main__":
    valores = [1000,10000, 10, 100]
    pesos   = [10, 1000, 1, 3]
    print(mochila_greedy(13, valores, pesos))