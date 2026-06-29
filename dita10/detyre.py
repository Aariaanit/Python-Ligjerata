import json
from pathlib import Path

def shkruaj_dhe_proceso(file_path, numrat):
    with open(file_path, 'w') as file:
        json.dump({"numrat": numrat}, file)

    # Lexo numrat nga skedari JSON
    with open(file_path, 'r') as file:
        data = json.load(file)
        numrat = data['numrat']
    
    # Gjej vlerën maksimale dhe minimale
    numri_max = max(numrat)
    numri_min = min(numrat)

    return numri_max, numri_min

def main():

    file_path = Path(__file__).with_name('numrat.json')
    numrat = [4, 7, 2, 10, 5, 9, 1, 8, 3, 6]
    numri_max, numri_min = shkruaj_dhe_proceso(file_path, numrat)
    
    print("Numri maksimal:", numri_max)
    print("Numri minimal:", numri_min)

if __name__ == "__main__":
    main()