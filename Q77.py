# Q77: Decorator
def deco(f):
    def wrapper(*a, **k):
        print('Before')
        r = f(*a, **k)
        print('After')
        return r
    return wrapper
@deco
def hello(): print('Hello')
hello()
print("This program is written and executed by Ankit, ERP: 007")
