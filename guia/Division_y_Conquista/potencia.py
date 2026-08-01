def potencia(b: int, n: int) -> int:
    if n == 0: return 1
    if n == 1: return b

    resul = potencia(b, n // 2)

    if n % 2 != 0:
        return b * resul * resul
    
    return resul * resul

# T(n) = T(n/2) + O(1) -> Complejidad O(log n) para numeros chicos.

def main():
    print(potencia(3,0))
    print(potencia(8,1))
    print(potencia(5,2))
    print(potencia(7,3))
    print(potencia(11,4))
    print(potencia(11,7))

main()