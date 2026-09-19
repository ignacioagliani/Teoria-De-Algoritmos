def operaciones(k):
    # Caso Base: OPT[0] = 0, OPT[1] = 1, OPT[2] = 2, OPT[3] = 3
    # OPT(x par) = 1 + min(OPT(x // 2), OPT(x - 1)); OPT(x impar) = 1 + OPT(x - 1)
    
    opt = [0] * (k + 1)

    for i in range(1, k + 1):
        if i % 2 == 0:
            opt[i] = 1 + min(opt[i // 2], opt[i - 1])
        else:
            opt[i] = 1 + opt[i - 1]

    return reconstruir(opt, k)

def reconstruir(opt, k):
    operaciones = []
    i = k
    while i > 0:
        if i % 2 != 0:
            operaciones.append("mas1")
            i -= 1
        else:
            if opt[i - 1] < opt[i // 2]:
                operaciones.append("mas1")
                i -= 1
            else:
                operaciones.append("por2")
                i //= 2

    return operaciones[::-1]
