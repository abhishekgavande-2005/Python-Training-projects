# Matrix Multiplication

r1 = int(input("Enter rows of A: "))
c1 = int(input("Enter columns of A: "))

r2 = int(input("Enter rows of B: "))
c2 = int(input("Enter columns of B: "))

if c1 != r2:
    print("Multiplication not possible")
else:
    A = []
    B = []

    print("Enter elements of Matrix A:")
    for i in range(r1):
        A.append(list(map(int, input().split())))

    print("Enter elements of Matrix B:")
    for i in range(r2):
        B.append(list(map(int, input().split())))

    result = []

    for i in range(r1):
        row = []
        for j in range(c2):
            sum = 0
            for k in range(c1):
                sum += A[i][k] * B[k][j]
            row.append(sum)
        result.append(row)

    print("Multiplication result:")
    for row in result:
        print(row)