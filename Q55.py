# Q55: Use generator with loop
def countdown(n):
    while n>0:
        yield n
        n -= 1
for x in countdown(5):
    print(x)
print("This program is written and executed by Ankit, ERP: 007")
