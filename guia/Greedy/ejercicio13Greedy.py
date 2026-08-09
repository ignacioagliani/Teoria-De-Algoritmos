# R -> Rango Cob.; 
def ubicar_antenas(R: int, km_casas: list[int]) -> list[int]:
    ordenado = sorted(km_casas)
    ubicaciones = []
    i = 0
    n = len(km_casas)

    while i < n:
        antena = i

        while antena + 1 < n and ordenado[antena+1] - ordenado[i] <= 2*R:
            antena += 1

        ubicaciones.append((ordenado[i] + ordenado[antena]) // 2)
        i = antena + 1

    return ubicaciones

# O(n log n)

if __name__ == "__main__":
    print(ubicar_antenas(50,[350,400,375,8,55,123,7,99]))
