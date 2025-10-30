# Q71: Print all Armstrong numbers in a range
a,b = map(int, input('From To: ').split())
res = [n for n in range(a,b+1) if sum(int(d)**len(str(n)) for d in str(n))==n]
print(res)
print("This program is written and executed by Ankit, ERP: 007")
