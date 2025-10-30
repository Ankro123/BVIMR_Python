# Q80: 3x3 matrix operations without numpy
A = [[1,2,3],[4,5,6],[7,8,9]]
B = [[9,8,7],[6,5,4],[3,2,1]]
# addition
C = [[A[i][j]+B[i][j] for j in range(3)] for i in range(3)]
# subtraction
D = [[A[i][j]-B[i][j] for j in range(3)] for i in range(3)]
# multiplication
E = [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
# transpose of A
T = [[A[j][i] for j in range(3)] for i in range(3)]
print('Add:', C)
print('Sub:', D)
print('Mul:', E)
print('Transpose A:', T)
print("This program is written and executed by Ankit, ERP: 007")
