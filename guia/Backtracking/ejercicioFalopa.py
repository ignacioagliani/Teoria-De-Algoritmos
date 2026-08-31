# Ejercicio de elaboracion propia: dar la cantidad total de combinaciones de dados que sumen
# un valor s, dado una cantidad de dados d, con una modificación. Pueden usarse todos o 
# algunos dados. Por ejemplo, con d = 3 y s = 5, posibles opciones son: [5], [4, 1] o
# [1, 2, 2].

def combinaciones_dados(cnt_dados: int, suma: int) -> list[list]:
    todas_tiradas = []
    combinaciones_dados_rec(cnt_dados, suma, [], todas_tiradas, 0)
    return todas_tiradas

def combinaciones_dados_rec(cnt_dados, objetivo, tirada_actual: set, todas_tiradas: set, cnt_tirada):
    if sum(tirada_actual) == objetivo and tirada_actual not in todas_tiradas:
        todas_tiradas.append(tirada_actual.copy())
        return
    
    if cnt_tirada == cnt_dados:
        return

    for n in range(1, 7):
        tirada_actual.append(n)
        combinaciones_dados_rec(cnt_dados, objetivo, tirada_actual, todas_tiradas, cnt_tirada + 1)
        tirada_actual.pop()

if __name__ == "__main__":
    print(combinaciones_dados(10,55))
