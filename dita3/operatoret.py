#Arithmetic operators
x = 2
y = 5

print(x + y)
print(x - y)
print(x * y)
print(y / x)
print(x % y)  #11 : 2 = 1
print(x ** y) #2 fuqi 5
print(101 // 4)
print()

#Assignment operators
print("Assignment operators")
x = 5
print(x)
x += 3  #x = x + 3
print(x)
x -= 3
print(x)
x *= 3
print(x)
x /= 3
print(x)
x %= 3
print(x)
x //= 3
print(x)
x **= 3
print(x)

print()      #Bitwise operators 
print("Bitwise operators")
        # 128 64 32 16 8 4 2 1  
        #  0   0  0  0 0 1 0 1 = 5
         
x = 4        # 4 = 0000000000000100
x &= 5       # 5 = 0000000000000101
print(x) # 4 & 5 = 0000000000000100

x = 5        # 5 = 0000000000000101
x |= 6       # 6 = 0000000000000110
print(x) # 5 | 6 = 0000000000000111

x = 5        # 5 = 0000000000000101
x ^= 3       # 3 = 0000000000000011
print(x) # 5 ^ 3 = 0000000000000110

print()

x = 5      # 5 = 0000000000000101
x <<= 3 
print(x) # 5 << 3 = 00000000000101000

x = 5
x >>= 3  #5 = 0000000000000000
print(x)

#Comparison operators
print("Comparison operators")
x = 5
y = 3

print(x == y)
print(x != y)
print(x > y)
print(x < y)
print(x >= y)
print(x <= y)

print("Logical operators")
#Logical operators
print(x > 3 and x < 10)
print(x < 3 or x < 10)
print(not(x > 3 and x < 10))

#Identity operators
print("Identity operators")
x = 20
y = "20"
print(x is y)
print(x is not y)

print("Membership operators")
#Membership operators

x = ["Arianit", "Tershnjaku"]

print("Arianit" in x)

print("Malsor" in x)


#`Bitwise operators
print(5 & 3) #and

# 5 = 0000000000000101
# 3 = 0000000000000011
# --------------------
# 1 = 0000000000000001

print(5 | 3) #or

print(6 ^ 3) #xor

print(3 << 2) #shift left

print(3 >> 2) #shift right

print(~4) #inverts
