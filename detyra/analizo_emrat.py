import json
from collections import Counter
from pathlib import Path


JSON_FILE = Path(__file__).with_name("prizren_banoret_shembull.json")


def lexo_banoret():
    with JSON_FILE.open("r", encoding="utf-8") as file:
        data = json.load(file)

    return data["banoret"]


def numeruesi_i_emrave(banoret):
    return Counter(banor["emri"] for banor in banoret)


def shfaq_emrat_me_te_shpeshte(numeruesi):
    max_perdorime = max(numeruesi.values())
    emrat = sorted(emri for emri, total in numeruesi.items() if total == max_perdorime)

    print("\nEmri/emrat qe perdoren me shume:")
    for emri in emrat:
        print(f"- {emri}: {max_perdorime} here")


def shfaq_emrat_me_pak_te_perdorur(numeruesi):
    min_perdorime = min(numeruesi.values())
    emrat = sorted(emri for emri, total in numeruesi.items() if total == min_perdorime)

    print("\nEmri/emrat qe perdoren me pak:")
    for emri in emrat:
        print(f"- {emri}: {min_perdorime} here")


def kerko_emer(numeruesi):
    kerkimi = input("\nShkruaj emrin qe do ta kerkosh: ").strip().lower()

    if not kerkimi:
        print("Nuk shkrove asnje emer.")
        return

    rezultatet = {
        emri: total
        for emri, total in numeruesi.items()
        if kerkimi in emri.lower()
    }

    if not rezultatet:
        print(f"Nuk u gjet asnje emer qe permban: {kerkimi}")
        return

    print("\nRezultatet e kerkimit:")
    for emri, total in sorted(rezultatet.items()):
        print(f"- {emri}: {total} here")


def shfaq_top_emrat(numeruesi):
    try:
        sa = int(input("\nSa emra do t'i shfaqesh? "))
    except ValueError:
        print("Shkruaj nje numer te vlefshem.")
        return

    if sa <= 0:
        print("Numri duhet te jete me i madh se 0.")
        return

    print(f"\nTop {sa} emrat me te perdorur:")
    for emri, total in numeruesi.most_common(sa):
        print(f"- {emri}: {total} here")


def menu():
    banoret = lexo_banoret()
    numeruesi = numeruesi_i_emrave(banoret)

    while True:
        print("\n--- Analiza e emrave ---")
        print("1. Shfaq emrin qe perdoret me shume")
        print("2. Shfaq emrin qe perdoret me pak")
        print("3. Kerko nje emer")
        print("4. Shfaq top emrat me te perdorur")
        print("5. Dil")

        zgjedhja = input("Zgjedh nje opsion: ").strip()

        if zgjedhja == "1":
            shfaq_emrat_me_te_shpeshte(numeruesi)
        elif zgjedhja == "2":
            shfaq_emrat_me_pak_te_perdorur(numeruesi)
        elif zgjedhja == "3":
            kerko_emer(numeruesi)
        elif zgjedhja == "4":
            shfaq_top_emrat(numeruesi)
        elif zgjedhja == "5":
            print("Programi u mbyll.")
            break
        else:
            print("Zgjedhje e pavlefshme. Provo perseri.")


if __name__ == "__main__":
    menu()
