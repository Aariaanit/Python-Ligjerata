
numrat = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]



















sum_cift = 0
sum_tek = 0

for numri in numrat:
    if numri % 2 == 0:
        sum_cift += numri
    else:
        sum_tek += numri

print(f"Shuma e çiftëve është: {sum_cift}")
print(f"Shuma e tekëve është: {sum_tek}")