#Python Loops
#Python has two primitive loop commands: while loops and for loops

#While Loop

i = 1
while i <= 10:
    print(i)
    i += 1
  
print() 
#Break
i = 1
while i <= 10: 
    print(i)
    if i == 3:
        break
    i += 1

print() 
#Continue
i = 0
while i < 6:
    i += 1
    if i == 3:
        continue
    print(i)

print() 
#Else Statement
x = 1
while x <= 10:
    print(x)
    x += 1
else:
    print("X eshte me i madh se 10")
    
while True:
    print("this will print forever.")