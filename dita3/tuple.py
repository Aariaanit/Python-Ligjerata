#Tuples are used to store multiple items in a single variable.
#Tuple is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Set, and Dictionary, all with different qualities and usage.

text = ('Shkolla', 'Digjitale', 'Prizren')
print(text)

print(len(text))

name = ('Arianit', 'Tershnjaku', 28, True)
print(type(name))

print(name[1])

if 'Arianit' in name:
    print("Arianit")
    
x = list(name)
x.append(80)

name = tuple(x)
print(name)