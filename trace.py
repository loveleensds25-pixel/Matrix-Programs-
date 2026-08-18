n = int(input("Enter order of square matrix: "))
X = []
print("Enter elements of Matrix:")
for i in range(n):
    row = []
    for j in range(n):
        row.append(int(input()))
    X.append(row)
trace = 0
for i in range(n):
    trace = trace + X[i][i]

print("Trace of matrix:", trace)