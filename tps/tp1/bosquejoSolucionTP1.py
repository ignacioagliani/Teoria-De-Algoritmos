def juego(monedas: list[int]) -> tuple[list[int], list[int]]:
    mateo = []
    sofia = []
    cnt_monedas = 0
    ini, fin = 0, len(monedas)

    while cnt_monedas < len(monedas):
        # Primero sofia
        mayor_moneda, en_derecha = determinar_mayor(monedas[ini:fin])
        sofia.append(mayor_moneda)
        if en_derecha:
            fin -= 1
        else:
            ini += 1

        cnt_monedas += 1
        if cnt_monedas == len(monedas):
            break

        # Ahora mateo
        menor_moneda, en_derecha = determinar_menor(monedas[ini:fin])
        mateo.append(menor_moneda)
        if en_derecha:
            fin -= 1
        else:
            ini += 1

        cnt_monedas += 1

    return sofia, mateo

def determinar_menor(monedas: list[int]) -> tuple[int, bool]:
    return (monedas[0], False) if monedas[0] < monedas[-1] else (monedas[-1], True)

def determinar_mayor(monedas: list[int]) -> tuple[int, bool]:
    return (monedas[0], False) if monedas[0] > monedas[-1] else (monedas[-1], True)

if __name__ == "__main__":
    monedas_len_par = [1,2,3,4,5,6]
    monedas_len_par_mezclada = [1,9,8,4,1,6]
    monedas_len_impar = [1,2,3,4,5,6,7]
    monedas_len_impar_mezclada = [1,9,0,8,4,1,6]

    sofia, mateo = juego(monedas_len_impar_mezclada)
    print(f"Sofia: {sofia}")
    print(f"Mateo: {mateo}")