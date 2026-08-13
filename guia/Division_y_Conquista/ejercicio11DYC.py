def aparece_mas_dos_tercios_rec(arr: list):
    if len(arr) == 1:
        return arr[0]

    parejas = [] if len(arr) % 2 == 0 else [arr[len(arr) - 1]]  # Si largo es impar, le doy chance al ultimo
    fin_rango = len(arr) if len(arr) % 2 == 0 else len(arr) - 1

    for i in range(0, fin_rango, 2):
        if arr[i] == arr[i + 1]: parejas.append(arr[i])

    candidato = aparece_mas_dos_tercios_rec(parejas) if parejas != [] else None

    return candidato

def aparece_mas_dos_tercios(arr: list) -> bool:
    candidato = aparece_mas_dos_tercios_rec(arr)

    if candidato is not None and arr.count(candidato) > len(arr) // (3 / 2):
        return True
    return False

# Ecuación de recurrencia: T(n) = T(n / 2) + O(n) -> El algoritmo es O(n).

if __name__ == "__main__":
    print(aparece_mas_dos_tercios([0,1,1,0]))