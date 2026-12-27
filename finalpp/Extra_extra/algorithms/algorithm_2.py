def solve(a, b):
    # проверки
    if not a or not a[0]:
        return "Must be full and square"
    n = len(a)
    for row in a:
        if len(row) != n:
            return "Must be square"
    if len(b) != n:
        return "Must be full"


    #логика
    m = []
    for i in range(n):
        new_row = [float(x) for x in a[i]]
        new_row.append(float(b[i]))
        m.append(new_row)

    max_val = max(abs(x) for row in a for x in row)
    eps = 1e-12 * max_val

    for col in range(n):
        best_row = col
        for row in range(col + 1, n):
            if abs(m[row][col]) > abs(m[best_row][col]):
                best_row = row
        if abs(m[best_row][col]) <= eps:
            return "No unique solution"
        m[col], m[best_row] = m[best_row], m[col]
        pivot = m[col][col]
        for row in range(col + 1, n):
            factor = m[row][col] / pivot
            for k in range(col, n + 1):
                m[row][k] -= factor * m[col][k]
    x = [0.0] * n
    for i in range(n - 1, -1, -1):
        s = 0.0
        for j in range(i + 1, n):
            s += m[i][j] * x[j]
        x[i] = (m[i][n] - s) / m[i][i]

    return x