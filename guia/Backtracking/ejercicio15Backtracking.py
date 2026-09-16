def max_grupos_bodegon(P, W):
    if sum(P) <= W: return P
    return max_grupos_bodegon_rec(P, W, 0, [], [])

def max_grupos_bodegon_rec(P, W, i, grupo_actual, mejor_grupo):
    if i == len(P):
        if sum(grupo_actual) > W and sum(mejor_grupo) > W: return []
        if sum(grupo_actual) > W: return mejor_grupo
        if sum(mejor_grupo) > W: return grupo_actual
        return mejor_grupo if W - sum(mejor_grupo) < W - sum(grupo_actual) else grupo_actual[:]

    if sum(grupo_actual) + P[i] > W:
        return max_grupos_bodegon_rec(P, W, i + 1, grupo_actual, mejor_grupo)

    no_incluyo = max_grupos_bodegon_rec(P, W, i + 1, grupo_actual, mejor_grupo)
    grupo_actual.append(P[i])
    mejor_grupo = max_grupos_bodegon_rec(P, W, i + 1, grupo_actual, no_incluyo)
    grupo_actual.pop()

    return mejor_grupo
