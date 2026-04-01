#Python PIP
print("\n Python PIP")
#PIP is a package manager for Python packages, or modules if you like.
#A package contains all the files you need for a module.
#Modules are Python code libraries you can include in your project.

#Using a Package
#pip install camelcase
#pip list

import camelcase

# Create a camelcase converter
c = camelcase.CamelCase()

# Convert strings
result = c.hump('hello_world')  # Returns 'HelloWorld'
print(result)
