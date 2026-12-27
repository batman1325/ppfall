from algorithms import algorithm_1, algorithm_2, algorithm_3, algorithm_4
from tests import test_algorithms
def type_check(m):
    size = int(len(m[0]))
    for i in range(len(m)):
        if (size!=len(m[i])):
            return "size_error"
        for j in range(len(m[i])):
            if type(m[i][j])!=type(1) and type(m[i][j])!=type(1):
                return "type_error"
    return "accepted"
def get_matrix():
    print("Write the sizes of the matrix:")
    l = (input()).split(' ')
    n = int(l[0])
    m = int(l[1])
    print("Write matrix numbers:")
    a = []
    for i in range(n):
        l = (input()).split(' ')
        if len(l)!=m:
            return "matrix_format_error"
        row = []
        for j in range(m):
            row.append(int(l[j]))
        a.append(row)
    proverka = type_check(a)
    if proverka=="accepted":
        return a
    else:
        return proverka
def show_matrix(m):
    if type(m)==type(''):
        print(m)
    else:
        for i in range(len(m)):
            for j in range(len(m[i])):
                print(m[i][j],end=' ')
            print('')
#testing functions
def test_addition():
    result=[]
    for i in range(3):
        result.append(algorithm_1.add(test_algorithms.a[i],test_algorithms.b[i]) )
    teoretical_result = test_algorithms.res_add
    if result==teoretical_result: return True
    else: return False
def test_multiplication():
    result=[]
    for i in range(3):
        result.append(algorithm_1.mult(test_algorithms.a[i],test_algorithms.b[i]) )
    teoretical_result = test_algorithms.res_mult
    if result==teoretical_result: return True
    else: return False
def test_sle_solver():
    result=[]
    for i in range(3):
        result.append(algorithm_2.solve(test_algorithms.a[i],test_algorithms.b_sle[i][0]) )
    teoretical_result = test_algorithms.res_sle
    if result==teoretical_result: return True
    else: return False
def test_determinant():
    result=[]
    for i in range(3):
        result.append(algorithm_3.determinant(test_algorithms.a[i]) )
    teoretical_result = test_algorithms.res_det
    if result==teoretical_result: return True
    else: return False
def test_inverse():
    result=[]
    for i in range(3):
        result.append(algorithm_4.inverse(test_algorithms.a[i]) )
    teoretical_result = test_algorithms.res_inv
    if result==teoretical_result: return True
    else: return False
def test_syntax_error():
    format=[]
    for i in range(3):
        format.append(test_algorithms.wrong_input[i])
    if type(algorithm_3.determinant(format[1]))!=type(''):
        return False
    if type(algorithm_1.check(format[0])) != type(''):
        return False
    if type_check(format[2]) == "accepted":
        return False
    return True
def test_all():
    return test_addition() and test_multiplication() and test_sle_solver() and test_determinant() and test_inverse() and test_syntax_error()
test = test_all() 
num = 0
while (test):
    print("========================================")
    print("      MATHEMATICAL PYTHON LIBRARY")
    print("========================================")
    print("1. Run Algorithm 1")
    print("2. Run Algorithm 2")
    print("3. Run Algorithm 3")
    print("4. Run Algorithm 4")
    print("5. Exit")
    num = int(input())
    if num==5:
        break
    if num==4:
        print("For inverse please use square matrix")
        a = get_matrix()
        if type(a)==type(''):
            print(a)
            continue
        inv_a = algorithm_4.inverse(a)
        show_matrix(inv_a)
    if num==3:
        print("For determinant please use square matrix")
        a = get_matrix()
        if type(a)==type(''):
            print(a)
            continue
        det = algorithm_3.determinant(a)
        print(det)
    if num==2:
        print("For SLE first write martix n to n then matrix 1 to n")
        a = get_matrix()
        if type(a)==type(''):
            print(a)
            continue
        b = get_matrix()
        if type(b)==type(''):
            print(b)
            continue
        b = b[0]
        c = algorithm_2.solve(a,b)
        if type(c)==type(''):
            print(c)
        else:
            for i in range(len(c)):
                print(c[i],end=' ')
            print('')
    if num==1:
        print("Choose addition or multiplication:")
        print("1. Addition 1")
        print("2. Multiplication 2")
        num = int(input())
        if num==1:
            print("Please use matrix with same sizes")
        if num == 2:
            print("Please use matrix with n x m and m x k sizes")
        a = get_matrix()
        if type(a)==type(''):
            print(a)
            continue
        b = get_matrix()
        if type(b)==type(''):
            print(b)
            continue
        if num == 1:
            c = algorithm_1.add(a,b)
            show_matrix(c)
        if num == 2:
            c = algorithm_1.mult(a,b)
            show_matrix(c)
if not test:
    print("Something is wrong...")