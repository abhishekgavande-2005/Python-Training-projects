# Matrix Addition

r = int(input("Enter rows: "))
c = int(input("Enter columns: "))

A = []
B = []

print("Enter elements of Matrix A:")
for i in range(r):
    row = list(map(int, input().split()))
    A.append(row)

print("Enter elements of Matrix B:")
for i in range(r):
    row = list(map(int, input().split()))
    B.append(row)

result = []

for i in range(r):
    row = []
    for j in range(c):
        row.append(A[i][j] + B[i][j])
    result.append(row)

print("Sum of matrices:")
for row in result:
    print(row)