# Q54: Simple generator
def gen(n):
    for i in range(n):
        yield i*i
for v in gen(5):
    print(v)
print("This program is written and executed by Ankit, ERP: 007")
