# Pjestuesit e 3 dhe 5 në një rang të caktuar
rang = range(1, 101)

# Përdorimi i for loop për të gjetur numrat të pjestueshëm me 3 dhe 5
for numri in rang:
    if numri % 3 == 0 and numri % 5 == 0:
        print(f"{numri} është i pjestueshëm me 3 dhe 5.")
    elif numri % 3 == 0:
        print(f"{numri} është i pjestueshëm vetëm me 3.")
    elif numri % 5 == 0:
        print(f"{numri} është i pjestueshëm vetëm me 5.")
    else:
        print(f"{numri} nuk është i pjestueshëm as me 3 as me 5.")