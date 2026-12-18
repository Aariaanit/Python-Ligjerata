# Python Numbers (int float complex)
print("Python Numbers")

# INT, or integer, is a whole number, positive or negative, without decimals, of unlimited length.

x = 5
y = 999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999

z = -5378

print(x)
print(y)
print(z)

# To verify the type of any object in Python, use the type() function:
print(type(x)) 
print(type(y))
print(type(z)) 


# FLOAT, or "floating point number" is a number, positive or negative, containing one or more decimals.
a = 3.40
b = 1.0
c = -12.79

print(a, b, c)
print(type(a))
print(type(b))
print(type(c))

d = 25e3
e = 12E4
f = -47.7e100

print(d, e, f)
print(type(d))
print(type(e))
print(type(f))

# Complex numbers are written with a "j" as the imaginary part
x1 = 3+5j
x2 = 5j
x3 = -5j

print(x1, x2, x3)
print(type(x1))
print(type(x2))
print(type(x3))

#Type Conversion - You can convert from one type to another with the int(), float(), and complex() methods:

x = 10    # int
y = 2.7  # float
z = 2j   # complex

#convert from int to float:
a = float(x)

#convert from float to int:
b = int(y)

#convert from int to complex:
c = complex(x)

print(a)
print(b)
print(c)

print(type(a))
print(type(b))
print(type(c))


# Random Number - Python does not have a random() function to make a random number, but Python has a built-in module called random that can be used to make random numbers:

import random

print(random.randrange(10, 100))
print()


#Python Casting
print("Python Casting")

x = int(1)   # x will be 1
y = int(2.8) # y will be 2
z = int("3") # z will be 3
print(x, y, z)  

x = float(1)     # x will be 1.0
y = float(2.8)   # y will be 2.8
z = float("3")   # z will be 3.0
w = float("4.2") # w will be 4.2
print(x, y, z, w)

x = str("s1") # x will be 's1'
y = str(2)    # y will be '2'
y2 = str(2)  
y3 = y + y2
print(y3)
z = str(3.0)  # z will be '3.0'
print(x, y, z)