# Q53: Create and use custom iterator
class Count:
    def __init__(self, n): self.i=0; self.n=n
    def __iter__(self): return self
    def __next__(self):
        if self.i>=self.n: raise StopIteration
        self.i += 1
        return self.i
for x in Count(5):
    print(x)
print("This program is written and executed by Ankit, ERP: 007")
