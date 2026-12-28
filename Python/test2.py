class Person:
    def __init__(self,name,age):
       self.name = name
       self.age = age
    def fun(self):
      print("Hello, my name is " + self.name)


p1 = Person("aryan",24)
p1.fun()