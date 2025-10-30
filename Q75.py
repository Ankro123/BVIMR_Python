# Q75: Global variables with nested function
g = 1
def outer():
    global g
    g = 5
    def inner():
        nonlocal_var = 'inner'  # demonstration only
    inner()
outer()
print('g =', g)
print("This program is written and executed by Ankit, ERP: 007")
