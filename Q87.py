# Q87: Define class, create object and access properties
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def greet(self):
        print(f'Hi, I am {self.name}, {self.age}')
p = Person('Ankit', 20)
p.greet()
print("This program is written and executed by Ankit, ERP: 007")
