#Sets are used to store multiple items in a single variable.
#Set is one of 4 built-in data types in Python used to store collections of data, the other 3 are List, Tuple, and Dictionary, all with different qualities and usage.

x = {10, 20, 30}
print(x)

print(len(x))
 
name = {'Arianit', 'Tershnjaku', 28, True}
print(type(name))

text = {"Shkolla", "Digjitale", "Prizren"}
print(text)

for i in text:
    print(i)
    
print("Prizren" in text)

text.add("Prishtine")
print(text)

#text.update()

text.remove("Prishtine")
print(text)