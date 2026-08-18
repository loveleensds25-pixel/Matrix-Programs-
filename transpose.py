def transpose(A):
    result = []
    for j in range(len(A[0])):
        row = []
        for i in range(len(A)):
            row.append(A[i][j])
        result.append(row)
    return result
A = [
    [1, 2, 3],
    [4, 5, 6]
]
print("Original Matrix:")
for row in A:
    print(row)
print("\nTranspose of Matrix:")
T = transpose(A)
for row in T:
    print(row)