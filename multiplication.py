r1 = int(input("Enter rows of first matrix: "))
c1 = int(input("Enter columns of first matrix: "))

r2 = int(input("Enter rows of second matrix: "))
c2 = int(input("Enter columns of second matrix: "))

if c1 != r2:
    print("Matrix multiplication is not possible." \
    "Please enter matrix with corect dimensions ")
else:
    A = []
    B = []

    print("Enter Matrix A: ")
    for i in range(r1):
        row = []
        for j in range(c1):
            row.append(int(input()))
        A.append(row)

    print("Enter Matrix B: ")
    for i in range(r2):
        row = []
        for j in range(c2):
            row.append(int(input()))
        B.append(row)

    C = []

    for i in range(r1) :
        row = []
        for j in range(c2) :
            total = 0

            for k in range(c1) :
                total = total + A[i][k] * B[k][j]

            row.append(total)

        C.append(row)

    print("Matrix multiplication:")
    for row in C:
        print(row)