# Q78: Decorator with argument
def repeat(n):
    def outer(f):
        def wrapper(*a, **k):
            for _ in range(n): f(*a, **k)
        return wrapper
    return outer
@repeat(3)
def hi(): print('Hi')
hi()
print("This program is written and executed by Ankit, ERP: 007")
