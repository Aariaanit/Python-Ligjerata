# Python Data Types

# Text Type:str
a = str("Shkolla Verore")
a1 = str(5)
print(a)
print(a1)

# Numeric Types:	int, float, complex
b = int(5)
c = float(5.5)
d = complex(3j)

print(b, c, d)

# List
phones = list(("Iphone", "Samsung", "HTC"))
print(phones)

# Tuple
laptop = tuple(("Dell", "Lenovo", "HP"))
print(laptop)

# Range
x = range(10)
print(x)

# Dictionary
value = dict(name="Arianit", age=29)
print(value)

# Sets
planguage = set(("Python", "Java", "PHP"))
print(planguage)

# Frozenset
fruits = frozenset(("Apple", "Banana", "Orange"))
print(fruits)

# Boolean
a = bool(True)
print(a)

# Bytes
b = bytes(3)
print(b)
# Bytesarray
c = bytearray(3)
print(c)

# Memory View
memory = memoryview(bytes(8237482378))
print(memory)