# Dictionaries are used to store data values in key:value pairs.
# A dictionary is a collection which is ordered*, changeable and do not allow duplicates.
text = {
    "First Name": "Arianit", 
    "Last Name": "Tershnjaku",
    "Age": 31
}
print(text)

print(text["First Name"])

print(len(text))

print(type(text))

laptop = dict(
    name = "Dell", 
    model = "E7440", 
    color = ["Black", "Grey"]
    )

print(laptop) 

x = laptop["model"]
print(x)

x = laptop.get("model")
print(x)

laptop["model"]= "E7550"
print(laptop)

laptop.update({"model":"E7440"})
print(laptop)

laptop["SSD"]="256GB"
print(laptop)


