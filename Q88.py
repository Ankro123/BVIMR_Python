# Q88: Method overloading (simulated) and overriding
# Python doesn't support traditional overloading; use default args
class A:
    def f(self, x, y=0): return x+y
class B(A):
    def f(self, x, y=0):  # overriding
        return super().f(x,y) + 1
a = A(); b = B()
print(a.f(2), a.f(2,3))
print(b.f(2), b.f(2,3))
print("This program is written and executed by Ankit, ERP: 007")
