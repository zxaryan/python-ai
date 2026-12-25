# Basics

x = 3  # declearation
y = str(x)  # Type Casting
print(type(y)) # Get Type

# Global variables
x = "awesome"

def myfunc():
  print("Python is " + x)

myfunc()

# global variable
def myfunc():
  global x
  x = "fantastic"

myfunc()

print("Python is " + x)