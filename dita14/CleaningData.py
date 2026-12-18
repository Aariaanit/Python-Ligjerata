from pathlib import Path
import pandas as pd

# Data cleaning means fixing bad data in your data set.

# Bad data could be:
    # Empty cells
    # Data in wrong format
    # Wrong data
    # Duplicates1
    
# Empty cells

#Remove empty row 
df = pd.read_csv(Path(__file__).resolve().parent / 'data.csv')

new_df = df.dropna()

print(new_df.to_string())


#Replace empty value

df.fillna(130, inplace = True)

#Replace Using Mean, Median, or Mode
x = df["Calories"].mean()

df["Calories"].fillna(x, inplace = True)


# Wrong Format
# df['Date'] = pd.to_datetime(df['Date'])

# #Remove row
# df.dropna(subset=['Date'], inplace = True)

# print(df.to_string())

#Wrong Data
df.loc[10,'Duration'] = 60

for x in df.index:
  if df.loc[x, "Duration"] > 60:
    df.loc[x, "Duration"] = 60

print(df.to_string())


#Removing Duplicates
print(df.duplicated())

#Removing all duplicates
df.drop_duplicates(inplace = True)

print(df.to_string())

#Data Correlations
print(df.corr())