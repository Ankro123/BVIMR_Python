# Q65: Demonstrate global variable
g = 0
def set_g(x):
    global g
    g = x
set_g(5)
print('g =', g)
print("This program is written and executed by Ankit, ERP: 007")
