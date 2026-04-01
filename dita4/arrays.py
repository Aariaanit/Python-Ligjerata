#Python Arrays
#An array is a special variable, which can hold more than one value at a time.
text = ['Shkolla', 'Digjitale', 'Prizren']
print(text) 

print(type(text))

x = text[0]
print(x) 

text[2]="Prishtine"

print(text)
print(len(text))

for x in text:
  print(x)

text.append("Ferizaj")

print(text)

text.remove("Prishtine")

print(text)