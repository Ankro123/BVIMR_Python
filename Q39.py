# Q39: try, except and finally
try:
    x = 1/ int(input('Divider: '))
except Exception as e:
    print('Error:', e)
finally:
    print('Finally block runs')
print("This program is written and executed by Ankit, ERP: 007")
