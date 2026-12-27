def determinant(matrix):
    #проверки
    if not matrix or not matrix[0]:
        return "Must be filled and square"
    n = len(matrix)
    for row in matrix:
        if len(row) != n:
            return "Matrix must be square"
    #логика
    m = []
    for row in matrix:
        m.append([float(x) for x in row])
    max_val = max(abs(x) for row in m for x in row)
    eps = 1e-12 * max_val
    det = 1.0
    for col in range(n):
        best_row = col
        for row in range(col + 1, n):
            if abs(m[row][col]) > abs(m[best_row][col]):
                best_row = row
        if abs(m[best_row][col]) <= eps:
            return 0.0
        if best_row != col:
            m[col], m[best_row] = m[best_row], m[col]
            det = -det
        pivot = m[col][col]
        det *= pivot
        for row in range(col + 1, n):
            factor = m[row][col] / pivot
            for k in range(col, n):
                m[row][k] -= factor * m[col][k]
    return det