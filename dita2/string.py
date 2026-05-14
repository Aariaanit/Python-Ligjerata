#Python Strings
print("Python Strings")

a = "Python"
print(a)

text = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print(text)
 
txt = "Shkolla Digjitale"
print(txt[0]) 

name = "Shkolla Digitale Prizren"
print(len(name))
print("Prizren" in name)

if "Prizren" in name:
    print("Yes, 'Prizren' is present.")

print("Prizren" not in name)

# Slicing
print("Slicing")

text = "Shkolla Digjitale"
print(text[2:6])

print(text[:5])

print(text[5:])

print(text[-5:-2])

# Modify Strings
a = "Shkolla Digjitale"
print(a.upper())
print(a.lower())

b = "  Shkolla Digjitale  "
print(b.strip())

a = "Shkolla Digjitale"
print(a.replace("D", "J"))

a = "Shkolla, Digjitale"
c = a.split(",")
print(c)

# String Concatenation
a = "Arianit"
b = "Tershnjaku"
c = a + b
print(c)

d = a + " " + b
print(d)

# String Format
# As we learned in the Python Variables chapter, we cannot combine strings and numbers like this:

x = 28
#txt = "Value is:" + x
#print(txt)

x = 28
txt = "Value is: {}"
print(txt.format(x))

# Escape Character

text = "Shkolla Digjitale \"Prizren\" "
print(text)


# String Methods
print("String Methods")

txt = "python is FUN!"

x = txt.capitalize()

print(x)

txt = " Shkolla Digjitale Prizren Prizren "

x = txt.center(40,"-")

print(x)

x = txt.count("Prizren")

print(x)

x = txt.find("Digjitale")

print(x)