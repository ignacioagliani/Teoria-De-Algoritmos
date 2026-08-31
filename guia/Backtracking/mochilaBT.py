def mochila_optima_backtracking(elementos: list[tuple[int, int]], W: int) -> list[tuple[int, int]]:
    return list(mochila_optima_backtracking_recursiva(elementos, W, [], 0, 0))

def mochila_optima_backtracking_recursiva(elementos, W, usados:list, i, peso_usado):
    if peso_usado > W:
        return usados[:-1]
    
    if i == len(elementos):
        return usados.copy()

    sin_elemento = mochila_optima_backtracking_recursiva(elementos, W, usados, i + 1, peso_usado)

    usados.append(elementos[i])
    con_elemento = mochila_optima_backtracking_recursiva(elementos, W, usados, i + 1, peso_usado + elementos[i][1])
    usados.pop()

    return sin_elemento if sum(x[0] for x in sin_elemento) > sum(y[0] for y in con_elemento) else con_elemento

if __name__  == "__main__":
    print(mochila_optima_backtracking([(10,2), (100, 1), (30, 5), (15,7), (20, 3)], 10)) # elementos -> [valor, peso]
