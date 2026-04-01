#For Loops
# a = 1
# This is not valid syntax for a for loop in Python. 
# For loops in Python are typically used to iterate over a sequence (like a list, tuple, string, etc.) or to execute a block of code a specific number of times using the range() function.
# for a < 10: # 
#     print(a)
#     a+=1

x = [10, 20, 30]
for i in x:
    print(i) 
    
text = ['Shkolla', 'Digjitale', 'Prizren']
for i in text:
    print(i)
    
    
    
for i in 'Prizren':
    print(i)
    
#Break
print()

text = ['Shkolla', 'Digjitale', 'Prizren']
for i in text:
    print(i)
    if i == "Digjitale":
        break
    
print()   

text = ['Shkolla', 'Digjitale', 'Prizren']
for i in text:
    if i == "Prizren":
        break
    print(i)

print()
#Continue
text = ['Shkolla', 'Digjitale', 'Prizren']
for i in text:
    if i == "Digjitale":
        continue
    print(i)
print()
#Range

print("Range")
for x in range(6):
    print(x)

print()
 
for x in range(2,5):
    print(x)
  
print()

for x in range(2, 20, 2):
    print(x)
  

for x in range(6):
    print(x)
else:
    print("Finished!")
print()
print("Nested Loops")

name = ["Arianit", "Tershnjaku", 31]

text = ['Shkolla', 'Digjitale', 'Prizren']

for x in name:
    for y in text:
        print(x, y)