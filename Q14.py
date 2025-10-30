# Q14: Check leap year
y = int(input('Year: '))
is_leap = (y%4==0 and y%100!=0) or (y%400==0)
print(f'{y} is leap:' , is_leap)
print("This program is written and executed by Ankit, ERP: 007")
