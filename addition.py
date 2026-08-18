rows = int(input("Enter number of rows: "))
columns = int(input("Enter number of columns: "))

A = []
B = []

# ENTER ROWS AND COLUMNS OF MATRIX A 
print("Enter Matrix A:")
for i in range(rows):
    row = []
    for j in range(columns):
        row.append(int(input()))
    A.append(row)

# ENTER ROWS AND COLUMNS OF MATRIX B
print("Enter Matrix B:")
for i in range(rows):
    row = []
    for j in range(columns):
        row.append(int(input()))
    B.append(row)

# ADD BOTH MATRIX (SAME DIMENSIONS)
C = []

for i in range(rows):
    row = []
    for j in range(columns):
        row.append(A[i][j] + B[i][j])
    C.append(row)

print("Addition of matrices:")
for row in C:
    print(row)