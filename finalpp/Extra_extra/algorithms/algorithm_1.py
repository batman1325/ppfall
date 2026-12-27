def check(m):
    #проверка
    if not m or not m[0]:
        return "Matrix must be filled and rectangular"
    cols = len(m[0])
    for row in m:
        if len(row) != cols:
            return "Matrix must be square"
    #логика
    result = []
    for row in m:
        new_row = [float(x) for x in row]
        result.append(new_row)

    return result


def add(a, b):
    #проверки
    a = check(a)
    b = check(b)
    if a is None or b is None:
        return "None"

    rows = len(a)
    cols = len(a[0])
    if len(b) != rows or len(b[0]) != cols:
        return "Matrices must have same size"

    #логика
    result = []
    for i in range(rows):
        new_row = []
        for j in range(cols):
            new_row.append(a[i][j] + b[i][j])
        result.append(new_row)

    return result


def mult(a, b):
    #проверки
    a = check(a)
    b = check(b)
    if a is None or b is None:
        return "None"

    rows_a = len(a)
    cols_a = len(a[0])
    rows_b = len(b)
    cols_b = len(b[0])
    #логика
    
    # n m  m k
        # n m
        # 
    
    if cols_a != rows_b:
        return "Columns must be equal to rows"

    result = []
    for i in range(rows_a):
        new_row = []
        for j in range(cols_b):
            s = 0.0
            for k in range(cols_a):
                s += (a[i][k] * b[k][j])
            new_row.append(s)
        result.append(new_row)

    return result