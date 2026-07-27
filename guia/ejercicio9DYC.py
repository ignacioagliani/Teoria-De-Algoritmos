def mas_mitad(arr: list) -> bool:
    if len(arr) < 2:
        return True

    n = len(arr) // 2

    candidato, _ = _mas_mitad(arr, 0, len(arr))

    apariciones = 0
    for elemento in arr:
        if candidato == elemento:
            apariciones += 1

    return apariciones > n

def _mas_mitad(arr: list, ini: int, fin: int) -> tuple[any,int]:
    if fin - ini == 1:
        return arr[ini],1
    
    canIzq, cantIzq = _mas_mitad(arr, ini, (ini+fin)//2)
    canDer, cantDer = _mas_mitad(arr,(ini+fin)//2, fin)

    if canIzq == canDer: return canDer, cantIzq + cantDer

    cantIzq = sum(1 for x in range(ini, fin) if arr[x] == canIzq)
    cantDer = sum(1 for x in range(ini, fin) if arr[x] == canDer)

    return (canIzq, cantIzq) if cantIzq > cantDer else (canDer,cantDer)


def main():
    print(mas_mitad([]))
    print(mas_mitad([1]))
    print(mas_mitad([1,2]))
    print(mas_mitad([1,2,1]))
    print(mas_mitad([1,2,3,4]))
    print(mas_mitad([1,2,3]))
    print(mas_mitad([1,1,2,3, 1]))
    print(mas_mitad([1,1,2,2]))
main()
