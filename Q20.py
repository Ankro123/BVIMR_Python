# Q20: Perfect numbers from 1 to 2025
def is_perfect(n):
    if n<=1: return False
    return sum(i for i in range(1,n//2+1) if n%i==0)==n
perfects = [n for n in range(1, 2026) if is_perfect(n)]
print('Count:', len(perfects))
print(perfects)
print("This program is written and executed by Ankit, ERP: 007")
