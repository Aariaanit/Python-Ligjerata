#JSON in Python

import json

# some JSON:
x = '{ "fname":"Arianit", "lname":"Tershnjaku","age":29}'

print(x) 
print()
# parse x:
y = json.loads(x)

# the result is a Python dictionary:
print(y["lname"])
print()
# a Python object (dict):
x = {
  "fname":"Arianit", 
  "lname":"Tershnjaku",
  "age":28
}

# convert into JSON:
y = json.dumps(x)

# the result is a JSON string:
print(y)


#You can convert Python objects of the following types, into JSON strings:


print(json.dumps({"name": "Arianit", "age": 28}))
print(json.dumps(["Python", "Java"]))
print(json.dumps(("Javascript", "PHP")))
print(json.dumps("Shkolla Digjitale"))
print(json.dumps(42))
print(json.dumps(31.76))
print(json.dumps(True))
print(json.dumps(False))
print(json.dumps(None))




x = {
  "name": "Arianit",
  "age": 29,
  "married": True,
  "divorced": False,
  "children": ("Ann","Billy"),
  "pets": None,
  "cars": [
    {"model": "BMW 230", "mpg": 27.5},
    {"model": "Ford Edge", "mpg": 24.1}
  ]
}

# sort the result alphabetically by keys:
print(json.dumps(x, indent=4, sort_keys=True))
