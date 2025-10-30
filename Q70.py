# Q70: Function returns list/dict
def make(n): return list(range(n)), {i:i*i for i in range(n)}
lst, d = make(5)
print(lst, d)
print("This program is written and executed by Ankit, ERP: 007")
