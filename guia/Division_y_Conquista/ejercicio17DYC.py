# f(x) = ax + b
# f(f(x)) = (a1 * a2)x + (a1 * b2 + b1)
# f^n(c) = f(f(f(...))) = (a ^ n) + (a * b ^ n + b * n)

def componer(a1: int, a2: int, b1: int, b2: int) -> tuple[int, int]:
    return a1 * a2, (a1 * b2) + b1

def composicion_n(a: int, b: int, c: int, n: int) -> int:
    a, b = _composicion_n(a, b, c, n)
    return (a * c) + b

def _composicion_n(a: int, b: int, c: int, n: int) -> tuple[int, int]:
    if n == 1: return a, b

    x, y = _composicion_n(a, b, c, n // 2)

    if n % 2 == 0:
        return componer(x, x, y, y)

    v, w = componer(x, x, y, y)
    return componer(a, v, b, w)

def main():
    print("f(x) = 3x + 7 -> f¹¹(6) = ", composicion_n(3, 7, 6, 11)) # 1682893

main()