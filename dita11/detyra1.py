import datetime

def llogarit_perqindjen(vlera_fillestare, vlera_perfundim, lloji):
    if lloji == "rritje":
        perqindja = ((vlera_perfundim - vlera_fillestare) / vlera_fillestare) * 100
    elif lloji == "zbritje":
        perqindja = ((vlera_fillestare - vlera_perfundim) / vlera_fillestare) * 100
    else:
        return "Gabim: Specifikoni llojin si 'rritje' ose 'zbritje'."

    return perqindja

def main():
    vlera_fillestare = float(input("Jepni vlerën fillestare: "))
    vlera_perfundim = float(input("Jepni vlerën e përfundimit: "))
    lloji = input("Dëshironi të llogaritë rritjen apo zbritjen? (rritje/zbritje): ")

    perqindja = llogarit_perqindjen(vlera_fillestare, vlera_perfundim, lloji)
    print("Perqindja e", lloji, "është:", perqindja, "%")

if __name__ == "__main__":
    main()