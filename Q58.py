# Q58: Menu based calculator
def add(a,b): return a+b
def sub(a,b): return a-b
def mul(a,b): return a*b
def div(a,b): return a/b if b!=0 else 'inf'
print('1:+ 2:- 3:* 4:/')
c = input('Choice: ')
a,b = map(float, input('a b: ').split())
ops = {'1':add,'2':sub,'3':mul,'4':div}
print('Result:', ops.get(c, lambda x,y:'?')(a,b))
print("This program is written and executed by Ankit, ERP: 007")
