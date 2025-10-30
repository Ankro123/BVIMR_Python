# Q81: Matrix ops with and without NumPy
# Without NumPy (reuse Q80 logic) - shown above
# With NumPy:
import numpy as np
A = np.array([[1,2,3],[4,5,6],[7,8,9]])
B = np.array([[9,8,7],[6,5,4],[3,2,1]])
print('Add:', A+B)
print('Mul:', A.dot(B))
print('Transpose A:', A.T)
print("This program is written and executed by Ankit, ERP: 007")
