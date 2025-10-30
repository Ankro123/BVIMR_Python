# Q56: Chain generators
def gen1():
    for i in range(3): yield i
def gen2():
    for i in range(3,6): yield i
for x in (x for g in (gen1(), gen2()) for x in g):
    print(x)
print("This program is written and executed by Ankit, ERP: 007")
