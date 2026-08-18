rows = int(input("Enter number of rows: "))
columns = int(input("Enter number of columns: "))

A = []

print("Enter Matrix:")
for i in range(rows):
    row = []
    for j in range(columns):
        row.append(int(input()))
    A.append(row)

k = int(input("Enter scalar: "))

C = []

for i in range(rows):
    row = []
    for j in range(columns):
        row.append(A[i][j] * k)
    C.append(row)

print("Scalar multiplication:")
for row in C:
    print(row)