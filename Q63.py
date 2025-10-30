# Q63: Factorial without recursion
def fact(n):
    r = 1
    for i in range(2,n+1): r *= i
    return r
print(fact(int(input('n: '))))
print("This program is written and executed by Ankit, ERP: 007")
