# Q13: Calculate age on given date (birthdate input as YYYY-MM-DD)
from datetime import datetime, date
b = input('Enter birthdate (YYYY-MM-DD): ')
bd = datetime.strptime(b, '%Y-%m-%d').date()
today = date.today()
age = today.year - bd.year - ((today.month, today.day) < (bd.month, bd.day))
print('Age:', age)
print("This program is written and executed by Ankit, ERP: 007")
