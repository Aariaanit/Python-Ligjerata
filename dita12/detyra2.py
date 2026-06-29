try:
    # Hapja e skedarit për lexim
    with open("demofile.txt", "r") as file:
        # Leximi i numrave nga skedari
        numrat = file.read().split()
        
        # Kontrolli nëse lista e numrave është e zbrazët
        if not numrat:
            raise Exception("Skedari është bosh")
        
        # Shumëzimi i çdo numri me faktorin 10
        for numër in numrat:
            rezultati = float(numër) * 10
            print(rezultati)
except FileNotFoundError:
    print("Skedari nuk u gjet")
except Exception as e:
    print("Gabim:", e)