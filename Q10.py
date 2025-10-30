# Q10: Swap two variables - multiple ways
a, b = 5, 10
# method 1: tuple unpacking
a, b = b, a
print('swap1:', a, b)
# method 2: temporary variable
a, b = 5, 10
tmp = a; a = b; b = tmp
print('swap2:', a, b)
# method 3: arithmetic (works for numbers)
a, b = 5, 10
a = a + b; b = a - b; a = a - b
print('swap3:', a, b)
print("This program is written and executed by Ankit, ERP: 007")
