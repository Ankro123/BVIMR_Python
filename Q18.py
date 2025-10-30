# Q18: Print all prime, perfect and Armstrong numbers in a given range
a = int(input('From: ')); b = int(input('To: '))
primes=[]; perfects=[]; armstrongs=[]
for n in range(a, b+1):
    # prime
    if n>1 and all(n%i for i in range(2,int(n**0.5)+1)):
        primes.append(n)
    # perfect
    if n!=0 and sum(i for i in range(1,n//2+1) if n%i==0)==n:
        perfects.append(n)
    # armstrong
    if sum(int(d)**len(str(n)) for d in str(n))==n:
        armstrongs.append(n)
print('Primes:', primes)
print('Perfects:', perfects)
print('Armstrongs:', armstrongs)
print("This program is written and executed by Ankit, ERP: 007")
