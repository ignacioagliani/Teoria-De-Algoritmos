def escalones(n):
    # OPT(i) = OPT(i - 1) + OPT(i - 2) + OPT(i - 3)
    if n == 0 or n == 1: return 1
    if n == 2: return 2

    opt = [1] * (n + 1)
    opt[2] += 1

    for i in range(3, n + 1):
        opt[i] = opt[i - 3] + opt[i - 2] + opt[i - 1]

    return opt[n]
