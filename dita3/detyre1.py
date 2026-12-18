

vargu = input("Shkruaj një varg të numrave të plotë të ndara me hapësirë: ")

numrat = vargu.split()

shuma = 0
for numri in numrat:
    shuma += int(numri)
    
print("Shuma e numrave të parë në varg është:", shuma)


