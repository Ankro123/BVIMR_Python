# Q11: Swap three variables - multiple ways
a, b, c = 1, 2, 3
# method 1: tuple unpacking
a, b, c = c, a, b
print('swap1:', a, b, c)
# method 2: using temporary tuple
a, b, c = 1, 2, 3
tmp = (a, b, c)
a, b, c = tmp[2], tmp[0], tmp[1]
print('swap2:', a, b, c)
print("This program is written and executed by Ankit, ERP: 007")
