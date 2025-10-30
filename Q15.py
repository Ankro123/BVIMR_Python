# Q15: Check perfect number
n = int(input('Number: '))
s = sum(i for i in range(1, n//2+1) if n%i==0)
print(n, 'is perfect' if s==n and n!=0 else 'is not perfect')
print("This program is written and executed by Ankit, ERP: 007")
