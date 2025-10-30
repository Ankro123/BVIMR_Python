# Q25: Print patterns (12 simple patterns) - showing a few examples
n = 5
# pattern 1: right triangle
for i in range(1, n+1):
    print('*'*i)
# pattern 2: inverted
for i in range(n,0,-1):
    print('*'*i)
# pattern 3: square
for _ in range(n):
    print('* '*n)
print("This program is written and executed by Ankit, ERP: 007")
