"""
Tenemos una mochila con una capacidad W. Hay elementos a guardar, cada uno tiene un valor, y
un peso que ocupa de la capacidad total. Queremos maximizar el valor de lo que llevamos sin
exceder la capacidad. Implementar un algoritmo que, por programación dinámica, reciba los
valores y pesos de los elementos, y devuelva qué elementos deben ser guardados para
maximizar la ganancia total. Indicar y justificar la complejidad del algoritmo implementado.
"""

# Sea 'i' el indice del elemento que analizo y 'w' su peso disponible.
# Sea 'v_i' el valor del elemento 'i' y 'w_i' su peso.

#                                          No lo pongo: Opt(i - 1, w)
#                                         /
# Ecuación de Recurrencia: Opt(i, w) = max
#                                         \
#                                           Lo pongo: v_i + Opt(i - 1, w - w_i)  Si w_i <= w

def mochila_dinamica(W, pesos, valores):
    opt = [[0 for _ in range(W + 1)] for _ in range(len(pesos) + 1)] # filas: elementos; columnas: capacidades posibles

    for i in range(1, len(pesos) + 1):
        for w in range(W + 1):

            if w - pesos[i - 1] >= 0:
                opt[i][w] = max(opt[i - 1][w], valores[i - 1] + opt[i - 1][w - pesos[i - 1]])
            else:
                opt[i][w] = opt[i - 1][w]

    mochila = []
    return reconstruir_mochila(opt, mochila, len(pesos), W, pesos, valores)

def reconstruir_mochila(opt, mochila, i, w, pesos, valores):
    if i == 0:
        return mochila

    if opt[i][w] > opt[i - 1][w]:
        mochila.append((pesos[i - 1], valores[i - 1]))
        return reconstruir_mochila(opt, mochila, i - 1, w - pesos[i - 1], pesos, valores)

    return reconstruir_mochila(opt, mochila, i - 1, w, pesos, valores)


if __name__ == "__main__":
    print(mochila_dinamica(13, [1,20,3,45], [15,2,5,3]))