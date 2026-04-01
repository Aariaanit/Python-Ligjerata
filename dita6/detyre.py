for x in range(1, 4):
    for y in range(1, 4):
        print(x,y)

print()

def numri(x, y):
    if x <= y:
        print(x) 
        numri(x+2, y)
numri(0,10)
