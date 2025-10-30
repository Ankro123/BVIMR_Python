# Q41: Read file content using try/except/finally
fname = input('Filename to read: ')
try:
    f = open(fname, 'r')
    print(f.read())
except FileNotFoundError:
    print('File not found')
finally:
    try:
        f.close()
    except:
        pass
print("This program is written and executed by Ankit, ERP: 007")
