#A function is a block of code which only runs when it is called.
#You can pass data, known as parameters, into a function.
#A function can return data as a result.

#Creating a Function
def funki():
    print("Hello function!")

#Calling a Function
funki()

#Parameters 

def vlera(x,y,z):
    print(x+y+z)
    
vlera(12,15,2)
vlera(1,1,2)


def name(fname, lname):
    print(fname + " " + lname)

name("Arianit", "Tershnjaku")


#Arbitrary Arguments, *args

def nota(*vlera):
    print("Nota eshte: " , vlera[3])

nota(2, 3, 4, 5)

print()

def emri(**vlera):
    print("Emri eshte: " , vlera["fname"])

emri(fname = "Arianit", lname = "Tershnjaku")


#Default Parameter Value
def vlera( nota = 1):
    print("Nota eshte: " , nota)

vlera(2)
vlera()
vlera(5)

print("\nList as an Argument")
#List as an Argument
def phones(phone):
    for x in phone:
        print(x)

a = ["Iphone", "Samsung", "Xiaomi"]

phones(a)

print("\nReturns Values")
#Returns Values
def fun(x):
  return 5 * x

print(fun(3))
print(fun(5))
print(fun(9))


def fun(x):
  z = x * 5
  return z

print(fun(3))

print()
print("Recursion")
#Recursion

def numri(x, y):
    if x <= y:
        print(x) 
        numri(x+1, y)
numri(0,10)


print("\nRecursion Example Results")
#Recursion Example Results
#Fibonacci numbers using recursion
def rec(k):
  if(k > 0):
    result = k + rec(k - 1)
    print(result)
  else:
    result = 0
  return result

rec(6)


print("\nDetyre")

def incr_num(x, y):
    if x <= y:
        print(x) 
        incr_num(x+2, y)
incr_num(0,100)


