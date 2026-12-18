#Python Modules
print("\n Python Moduls")
#Consider a module to be the same as a code library.
#A file containing a set of functions you want to include in your application.

#Create a Module
#To create a module just save the code you want in a fil e with the file extension .py

import modulName as mn 
#import modulName

mn.text("Arianit")

#Variables in Module
a = mn.person["name"]
print(a)

# a = modulName.person["name"]
# print(a)


from modulName import person

print (person["age"])
# person.text("Arianit")  # This will cause an error because 'text' is not part of 'person'


import platform

x = platform.system()
print(x) 

 
x = dir(platform)
print(x)



 