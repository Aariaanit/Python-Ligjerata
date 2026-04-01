try:
    numri = float(input("Shkruani një numër: "))
    rezultati = numri * 10
    print("Shumëzimi i numrit me 10 është:", rezultati)
except ValueError:
    print("Ju lutem jepni një numër të vlefshëm.")