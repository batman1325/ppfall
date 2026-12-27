def inverse(a):
    #проверки
    if not a or not a[0]:
        return "Must be not empty and square"
    n = len(a)
    for row in a:
        if len(row) != n:
            return "Must be square"
    #копирование
    m = []
    for i in range(n):
        new_row = [float(x) for x in a[i]]

        for j in range(n):
            if i == j:
                new_row.append(1.0)
            else:
                new_row.append(0.0)
        m.append(new_row)

    max_val = max(abs(x) for row in a for x in row)
    eps = 1e-12 * max_val

    #гаусс
    for col in range(n):

        best_row = col
        for row in range(col + 1, n):
            if abs(m[row][col]) > abs(m[best_row][col]):
                best_row = row

        if abs(m[best_row][col]) <= eps:
            return "Inverse does not exist"

        m[col], m[best_row] = m[best_row], m[col]

        pivot = m[col][col]
        for k in range(col, 2 * n):
            m[col][k] /= pivot

        for row in range(n):
            if row != col:
                factor = m[row][col]
                for k in range(col, 2 * n):
                    m[row][k] -= factor * m[col][k]

    result = []
    for row in m:
        result.append(row[n:])

    return result