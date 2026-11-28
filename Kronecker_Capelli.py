def lin_str(v, n):
    s = str(v[n]) if v[n] != 0 else ""
    for j in range(n):
        if v[j] == 0:
            continue
        neg = v[j] < 0
        a = abs(v[j])
        if a == 1:
            body = f"x{j + 1}"
        elif a.zn != 1:
            body = f"({a})*x{j + 1}"
        else:
            body = f"{a}*x{j + 1}"
        if s == "":
            s = ("-" if neg else "") + body
        else:
            s += (" - " if neg else " + ") + body
    return s or "0"


def kpt(matrix, b, row, Frac, equation):
    n = len(matrix)
    print("\nНайдём общее решение неоднородной СЛАУ")

    piv = [next(c for c in range(n) if matrix[r][c] != 0) for r in range(row)]
    free = [c for c in range(n) if c not in piv]
    print("Свободные переменные: " + ", ".join(f"x{c + 1}" for c in free))

    x = [None] * n
    for f in free:
        x[f] = [Frac(0) for _ in range(n + 1)]
        x[f][f] = Frac(1)              # x_f = x_f

    for r in range(row - 1, -1, -1):
        p = piv[r]
        print(f"из уравнения: {equation(matrix, b, r, p)} получаем:", end=" ")
        v = [Frac(0) for _ in range(n + 1)]
        v[n] = b[r]
        for c in range(p + 1, n):
            if matrix[r][c] != 0:
                for j in range(n + 1):
                    v[j] = v[j] - matrix[r][c] * x[c][j]
        x[p] = [t / matrix[r][p] for t in v]
        print(f"x{p + 1} = {lin_str(x[p], n)}")

    print("\nОтвет: \nобщее решение:")
    for i in range(n):
        print(f"{lin_str(x[i], n)}")
    return x