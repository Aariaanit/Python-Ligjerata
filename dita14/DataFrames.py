import pandas as pd

data = {
  "calories": [420, 380, 390, 550, 660],
  "duration": [50, 40, 45, 60, 80]
}

#load data into a DataFrame object:
df = pd.DataFrame(data)

print(df) 

# print(df.loc[0])

# print(df.loc[[0, 4]])