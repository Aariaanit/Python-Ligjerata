#Python Scope
print("\n Python Scope")

#A variable is only available from inside the region it is created. This is called scope. 

#Local Scope
def vlera():
  x = 350 
  print(x)

vlera()
#print(x)


#Function inside function
def fun():
  x = 200
  def fun1():
    print(x)
  fun1()
  print(x)
fun()


#Global Scope
x = 100

def funi():
  print(x)

funi()

print(x)

#Global Keyword
print("\n Global Keyword")
#If you need to create a global variable, but are stuck in the local scope, you can use the global keyword.
#The global keyword makes the variable global.
def a():
  global x
  x = 300
  print(x)
a()

print(x)


x = 300

def vlera():
  global x
  x = 200

vlera()

print(x)