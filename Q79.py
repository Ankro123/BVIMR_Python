# Q79: Decorator using functools.wraps
from functools import wraps
def deco(f):
    @wraps(f)
    def wrapper(*a, **k):
        print('Calling', f.__name__)
        return f(*a, **k)
    return wrapper
@deco
def greet(): print('greet')
greet()
print("This program is written and executed by Ankit, ERP: 007")
