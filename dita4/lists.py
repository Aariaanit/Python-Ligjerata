#Lists are used to store multiple items in a single variable.
#Lists are one of 4 built-in data types in Python used to store collections of data, the other 3 are Tuple, Set, and Dictionary, all with different qualities and usage.

phones = ['Iphone', 'Samsung', 'HTC']
print(phones)

#length
print(len(phones))

x = [10, 20, 30] 

list1 = ["Arianit", 28, True, 40, "male"]
print(list1)
print(type(list1))

#The list() Constructor
name = (("Arianit", "Tershnjaku", 28))

print(name[1])

name = ["Arianit", "Tershnjaku", 28]
name[2] = 29
print(name)

#Insert items
name.insert(2, 28)
print(name)

#Append items
name.append(80)
print(name)

#Extend List
x = [10, 20, 30]
y = [15, 25,35]

x.extend(y)
print(x)

#Remove
x.remove(25)
print(x)

x.pop()
print(x)

x.clear()
print(x)

    # 0  1   2
x = [10, 20, 30]
print(x)


# Pyetje, Si te nxjerren vetem vlerat brenda listes 10, 20, 30
for i in x:
    print(i)

x = range(2, 10)
print(x)

for i in range(len(x)):
    print(x[i])
   
#Sort List
a = [21,1,2,29,3,78,123]
a.sort()
print(a)

a.sort(reverse=True)
print(a)

text = ['Shkolla', 'Digjitale', 'Prizren']
text.sort()
text.reverse()
print(text)