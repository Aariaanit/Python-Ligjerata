numri = int(input("Shkruaj një numër: "))

if numri % 3 == 0 and numri % 5 == 0:
    print("Numri është i plotpjesëtueshëm me 3 dhe 5.")
elif numri % 3 == 0:
    print("Numri është i plotpjesëtueshëm vetëm me 3.")
elif numri % 5 == 0:
    print("Numri është i plotpjesëtueshëm vetëm me 5.")
else:
    print("Numri nuk është i plotpjesëtueshëm as me 3 as me 5.")