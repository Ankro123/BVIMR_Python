# Q19: Print leap years from 1 to 2025 and count
def is_leap(y): return (y%4==0 and y%100!=0) or (y%400==0)
leaps = [y for y in range(1, 2026) if is_leap(y)]
print(len(leaps), 'leap years')
print(leaps)
print("This program is written and executed by Ankit, ERP: 007")
