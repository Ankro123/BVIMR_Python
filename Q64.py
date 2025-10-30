# Q64: Fibonacci non-recursive and recursive
def fib_iter(n):
    a,b = 0,1
    res=[]
    while a<=n:
        res.append(a); a,b = b,a+b
    return res
def fib_rec(n):
    if n<2: return n
    return fib_rec(n-1)+fib_rec(n-2)
print('Iter:', fib_iter(int(input('upto: '))))
# recursive example: print first 8 via fib_rec
print('Rec first 8:', [fib_rec(i) for i in range(8)])
print("This program is written and executed by Ankit, ERP: 007")
